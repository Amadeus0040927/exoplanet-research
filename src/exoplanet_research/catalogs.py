"""NASA Exoplanet Archive, ExoFOP-TESS, MAST TIC, and TESS sector curl catalog helpers."""

from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any

import lightkurve as lk
import pandas as pd
import requests
from astroquery.mast import Catalogs

NEA_TAP_URL = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync"
EXOFOP_CTOI_URL = "https://exofop.ipac.caltech.edu/tess/download_ctoi.php?sort=ctoi&output=csv"
EXOFOP_OBSNOTES_URL = "https://exofop.ipac.caltech.edu/tess/download_obsnotes.php?output=csv"
MAST_CURL_URL_TMPL = "https://archive.stsci.edu/missions/tess/download_scripts/sector/tesscurl_sector_{sector}_lc.sh"

_TIC_FITS_RE = re.compile(r"tess\d+-s(\d{4})-(\d{16})-\d+-[a-z]_lc\.fits")
_URL_RE = re.compile(r"https?://[^\s'\"\\]+_lc\.fits")


def _is_fresh(path: Path, max_age_days: float = 3.0) -> bool:
    if not path.exists() or path.stat().st_size == 0:
        return False
    age_days = (time.time() - path.stat().st_mtime) / 86400.0
    return age_days < max_age_days


def _parse_tic_int(val: Any) -> int | None:
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return None
    s = str(val).strip()
    if s.upper().startswith("TIC"):
        s = s[3:].strip()
    m = re.match(r"^(\d+)", s)
    return int(m.group(1)) if m else None


class KnownCatalogs:
    """Caches and cross-matches NASA confirmed planets, TOIs, CTOIs, and known EBs."""

    def __init__(self, data_dir: Path) -> None:
        self.cat_dir = data_dir / "catalogs"
        self.cat_dir.mkdir(parents=True, exist_ok=True)
        self.confirmed: dict[int, list[str]] = {}
        self.tois: dict[int, list[str]] = {}
        self.ctois: dict[int, list[str]] = {}
        self.obsnotes: set[int] = set()
        self.ebs: set[int] = set()
        self._tic_cache_path = self.cat_dir / "tic_params_cache.json"
        self._tic_cache: dict[str, dict[str, Any]] = {}
        if self._tic_cache_path.exists():
            try:
                self._tic_cache = json.loads(self._tic_cache_path.read_text(encoding="utf-8"))
            except Exception:
                self._tic_cache = {}

    def load_all(self, force_refresh: bool = False) -> None:
        self._load_confirmed(force_refresh=force_refresh)
        self._load_tois(force_refresh=force_refresh)
        self._load_ctois(force_refresh=force_refresh)
        self._load_obsnotes(force_refresh=force_refresh)
        self._load_tess_ebs(force_refresh=force_refresh)

    def _load_confirmed(self, force_refresh: bool = False) -> None:
        path = self.cat_dir / "nea_confirmed.csv"
        if force_refresh or not _is_fresh(path):
            q = "select tic_id,pl_name,pl_orbper,pl_rade from pscomppars where tic_id is not null"
            r = requests.get(NEA_TAP_URL, params={"query": q, "format": "csv"}, timeout=45)
            r.raise_for_status()
            path.write_text(r.text, encoding="utf-8")
        df = pd.read_csv(path)
        self.confirmed.clear()
        for _, row in df.iterrows():
            tid = _parse_tic_int(row.get("tic_id"))
            if tid is not None:
                self.confirmed.setdefault(tid, []).append(str(row.get("pl_name", "Confirmed")))

    def _load_tois(self, force_refresh: bool = False) -> None:
        path = self.cat_dir / "nea_toi.csv"
        if force_refresh or not _is_fresh(path):
            q = "select tid,toi,tfopwg_disp,pl_orbper,pl_rade from toi"
            r = requests.get(NEA_TAP_URL, params={"query": q, "format": "csv"}, timeout=45)
            r.raise_for_status()
            path.write_text(r.text, encoding="utf-8")
        df = pd.read_csv(path)
        self.tois.clear()
        for _, row in df.iterrows():
            tid = _parse_tic_int(row.get("tid"))
            if tid is not None:
                disp = row.get("tfopwg_disp", "")
                toi_num = row.get("toi", "")
                self.tois.setdefault(tid, []).append(f"TOI-{toi_num}({disp})")

    def _load_ctois(self, force_refresh: bool = False) -> None:
        path = self.cat_dir / "exofop_ctoi.csv"
        if force_refresh or not _is_fresh(path):
            try:
                r = requests.get(EXOFOP_CTOI_URL, timeout=60)
                r.raise_for_status()
                path.write_text(r.text, encoding="utf-8")
            except Exception as e:
                print(f"[warn] Could not refresh ExoFOP CTOI table: {e}")
                if not path.exists():
                    return
        df = pd.read_csv(path, low_memory=False)
        self.ctois.clear()
        for _, row in df.iterrows():
            tid = _parse_tic_int(row.get("TIC ID"))
            if tid is not None:
                cid = row.get("CTOI", "")
                self.ctois.setdefault(tid, []).append(f"CTOI-{cid}")

    def _load_obsnotes(self, force_refresh: bool = False) -> None:
        """Fetch ExoFOP-TESS bulk observing notes CSV to exclude already-reported stars upfront."""
        path = self.cat_dir / "exofop_obsnotes.csv"
        if force_refresh or not _is_fresh(path):
            try:
                r = requests.get(EXOFOP_OBSNOTES_URL, timeout=90)
                r.raise_for_status()
                path.write_bytes(r.content)
            except Exception as e:
                print(f"[warn] Could not refresh ExoFOP observing notes table: {e}")
                if not path.exists():
                    return
        if path.exists():
            import csv

            self.obsnotes.clear()
            with path.open("r", encoding="utf-8", errors="ignore") as fh:
                for row in csv.DictReader(fh):
                    tid = _parse_tic_int(row.get("TIC ID") or row.get("tic_id"))
                    if tid is not None:
                        self.obsnotes.add(tid)

    def _load_tess_ebs(self, force_refresh: bool = False) -> None:
        path = self.cat_dir / "tess_eb_prsa2022.csv"
        if force_refresh or not _is_fresh(path, max_age_days=30.0):
            try:
                # Villanova TESS Eclipsing Binary Catalog (Prsa et al. 2022, VizieR J/ApJS/258/16 via CfA mirror)
                r = requests.get(
                    "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv",
                    params={
                        "-source": "J/ApJS/258/16/tess-ebs",
                        "-out": "TIC",
                        "-out.max": "unlimited",
                    },
                    timeout=45,
                )
                r.raise_for_status()
                tics = []
                for ln in r.text.splitlines():
                    ln = ln.strip()
                    if not ln or ln.startswith("#"):
                        continue
                    tid = _parse_tic_int(ln.split("\t")[0])
                    if tid is not None:
                        tics.append(tid)
                if tics:
                    pd.DataFrame({"TIC": sorted(set(tics))}).to_csv(path, index=False)
            except Exception as e:
                print(f"[warn] Could not fetch Prsa+2022 TESS EB catalog (non-fatal): {e}")
                if not path.exists():
                    return
        if path.exists():
            df = pd.read_csv(path)
            col = "TIC" if "TIC" in df.columns else df.columns[0]
            self.ebs = {tid for v in df[col] if (tid := _parse_tic_int(v)) is not None}

    def lookup(self, tic_id: int) -> dict[str, Any]:
        """Return known status across all catalogs for a TIC ID."""
        return {
            "is_known": (
                tic_id in self.confirmed
                or tic_id in self.tois
                or tic_id in self.ctois
                or tic_id in self.obsnotes
                or tic_id in self.ebs
            ),
            "confirmed": self.confirmed.get(tic_id, []),
            "tois": self.tois.get(tic_id, []),
            "ctois": self.ctois.get(tic_id, []),
            "has_obsnote": tic_id in self.obsnotes,
            "is_eb": tic_id in self.ebs,
        }

    def known_tic_set(self) -> set[int]:
        return set(self.confirmed) | set(self.tois) | set(self.ctois) | self.obsnotes | self.ebs

    def get_tic_params(self, tic_ids: list[int], chunk_size: int = 200) -> dict[int, dict[str, Any]]:
        """Query MAST TIC v8 stellar parameters for a batch of TIC IDs with disk caching."""
        missing = [int(t) for t in tic_ids if str(int(t)) not in self._tic_cache]
        if missing:
            for i in range(0, len(missing), chunk_size):
                chunk = missing[i : i + chunk_size]
                try:
                    tbl = Catalogs.query_criteria(catalog="Tic", ID=chunk)
                    for row in tbl:
                        tid = _parse_tic_int(row["ID"])
                        if tid is None:
                            continue
                        rec = {}
                        for k in ("Tmag", "Teff", "rad", "mass", "logg", "rho", "contratio", "ra", "dec", "lumclass"):
                            if k in row.colnames:
                                val = row[k]
                                if val is None or (hasattr(val, "mask") and val.mask):
                                    rec[k] = None
                                else:
                                    try:
                                        fv = float(val)
                                        rec[k] = fv if pd.notna(fv) else None
                                    except (TypeError, ValueError):
                                        rec[k] = str(val)
                        self._tic_cache[str(tid)] = rec
                except Exception as e:
                    print(f"[warn] TIC batch query failed for chunk {i}: {e}")
            self._save_tic_cache()

        return {int(t): self._tic_cache.get(str(int(t)), {}) for t in tic_ids}

    def _save_tic_cache(self) -> None:
        self._tic_cache_path.write_text(json.dumps(self._tic_cache), encoding="utf-8")


def fetch_sector_lc_entries(sector: int, data_dir: Path) -> list[tuple[int, str]]:
    """Fetch official STScI MAST bulk curl script for a TESS sector and parse (tic_id, fits_url)."""
    cache_dir = data_dir / "sectors"
    cache_dir.mkdir(parents=True, exist_ok=True)
    sh_path = cache_dir / f"tesscurl_sector_{sector}_lc.sh"

    if not sh_path.exists() or sh_path.stat().st_size == 0:
        url = MAST_CURL_URL_TMPL.format(sector=sector)
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        sh_path.write_text(r.text, encoding="utf-8")

    entries: list[tuple[int, str]] = []
    seen: set[int] = set()
    for line in sh_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if "_lc.fits" not in line:
            continue
        m_url = _URL_RE.search(line)
        m_tic = _TIC_FITS_RE.search(line)
        if m_url and m_tic:
            tic_id = int(m_tic.group(2))
            if tic_id not in seen:
                seen.add(tic_id)
                entries.append((tic_id, m_url.group(0)))
    return entries


def download_and_read_fits_lc(fits_url: str, data_dir: Path) -> Any:
    """Download a TESS SPOC _lc.fits file (with local caching) and return a Lightkurve LightCurve."""
    fits_dir = data_dir / "fits"
    fits_dir.mkdir(parents=True, exist_ok=True)
    fname = fits_url.rsplit("/", 1)[-1]
    local_path = fits_dir / fname

    if not local_path.exists() or local_path.stat().st_size < 10_000:
        r = requests.get(fits_url, timeout=45)
        r.raise_for_status()
        local_path.write_bytes(r.content)

    return lk.io.read(str(local_path))
