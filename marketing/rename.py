# Namakan fail video ikut hari & tarikh post: 01-ISNIN-14DIS-kenali-pablo.mp4
import os, glob, datetime, re
HARI = ['ISNIN','SELASA','RABU','KHAMIS','JUMAAT','SABTU','AHAD']
start = datetime.date(2026, 12, 14)
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'video'))
for f in sorted(glob.glob('hari-*.mp4')):
    m = re.match(r'hari-(\d+)-(.+)\.mp4', f); n = int(m.group(1)); dt = start + datetime.timedelta(days=n-1)
    new = f'{n:02d}-{HARI[dt.weekday()]}-{dt.day}DIS-{m.group(2)}.mp4'
    os.replace(f, new); print(new)
