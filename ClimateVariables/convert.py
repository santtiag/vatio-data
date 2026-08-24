import csv

with open("variable_climaticas.csv") as f:
    lines = f.readlines()

# skip everything up to and including the -END HEADER- line
start = next(i for i, l in enumerate(lines) if "-END HEADER-" in l) + 1
reader = csv.DictReader(lines[start:])  # header row: YEAR,MO,DY,HR,T2M,PRECTOTCORR,RH2M

with open("variable_climaticas_out.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time", "temperature", "relative_humidity", "precipitation"])
    for r in reader:
        time = f"{int(r['YEAR']):04d}-{int(r['MO']):02d}-{int(r['DY']):02d}T{int(r['HR']):02d}:00"
        w.writerow([time, r["T2M"], r["RH2M"], r["PRECTOTCORR"]])

print("done")
