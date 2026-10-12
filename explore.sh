tail -n +2 datasets/bank.csv | wc -l
head -n 2 datasets/bank.csv | tail -n 1
head -n 3 datasets/bank.csv | tail -n 1
head -n 4 datasets/bank.csv | tail -n 1
grep -c ";строки;" datasets/bank.csv
grep -c ";1;" datasets/bank.csv
