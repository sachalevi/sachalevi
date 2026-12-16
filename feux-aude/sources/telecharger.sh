set -eu
mkdir -p brut
for dep in 34-herault 66-pyrenees-orientales; do
 n=${dep%%-*}
 curl --retry 2 -fsSL "https://raw.githubusercontent.com/gregoiredavid/france-geojson/master/departements/$dep/departement-$dep.geojson" -o brut/$n.json
 curl --retry 2 -fsSL "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/QUOT/Q_${n}_previous-1950-2024_RR-T-Vent.csv.gz" -o brut/$n.gz &
done
wait
curl --retry 2 -fsSL "https://meteofrance.s3.sbg.io.cloud.ovh.net/data/synchro_ftp/BASE/HOR/H_11_previous-2020-2024.csv.gz" -o brut/hor.gz
