set -eu
mkdir -p data
get(){ if [ ! -s "data/$1" ]; then curl --retry 2 -fsSL "$2" -o "data/$1.part"; mv "data/$1.part" "data/$1"; fi; }
get aude.json 'https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements/11-aude/departement-11-aude.geojson'
for s in previous-1950-2024 latest-2025-2026; do get "$s.gz" "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/QUOT/Q_11_${s}_RR-T-Vent.csv.gz"; done
for y in $(seq 2012 2025); do get "$y.csv" "https://firms.modaps.eosdis.nasa.gov/data/country/viirs-snpp/$y/viirs-snpp_${y}_France.csv"; done
for y in $(seq 2012 2025); do get "m$y.csv" "https://firms.modaps.eosdis.nasa.gov/data/country/modis/$y/modis_${y}_France.csv"; done
