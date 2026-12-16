cd /home/user/hyperframes/fact_tr_pyramid
P=work/scripts
python3 $P/s2mosaic.py wadi 32.35 28.70 32.95 29.10 15 > work/m_wadi.log 2>&1
python3 $P/dem.py wadi 32.35 28.70 32.95 29.10 11 >> work/m_wadi.log 2>&1
python3 $P/s2mosaic.py hatnub 30.70 27.35 31.30 27.85 15 > work/m_hatnub.log 2>&1
python3 $P/dem.py hatnub 30.70 27.35 31.30 27.85 11 >> work/m_hatnub.log 2>&1
python3 $P/s2mosaic.py aswan 32.60 23.85 33.20 24.35 15 > work/m_aswan.log 2>&1
python3 $P/dem.py aswan 32.60 23.85 33.20 24.35 11 >> work/m_aswan.log 2>&1
python3 $P/s2mosaic.py nl 2.5 50.5 7.8 54.0 200 2023-06 2023-07 2023-08 > work/m_nl.log 2>&1
python3 $P/dem.py nl 2.5 50.5 7.8 54.0 8 >> work/m_nl.log 2>&1
python3 $P/s2mosaic.py boston -71.9 41.9 -70.5 42.8 60 2023-06 2023-07 2023-08 2023-09 > work/m_boston.log 2>&1
python3 $P/dem.py boston -71.9 41.9 -70.5 42.8 10 >> work/m_boston.log 2>&1
echo ALLDONE >> work/m_boston.log
