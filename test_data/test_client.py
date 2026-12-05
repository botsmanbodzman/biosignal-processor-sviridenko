from pathlib import Path
import requests
import numpy as np
import matplotlib.pyplot as plt
base=Path(__file__).resolve().parent
with open(base/"raw_signal.txt","rb") as f:
    response=requests.post("http://127.0.0.1:8000/analyze",params={"fs":250},files={"file":("raw_signal.txt",f)},timeout=30)
response.raise_for_status()
result=response.json()
assert result["status"]=="success"
raw=np.array(result["raw_signal"]); filtered=np.array(result["filtered_signal"])
peaks=np.array(result["detected_events"]); t=np.arange(len(raw))/result["fs"]
reference=np.loadtxt(base/"reference_r.txt",dtype=int)
assert len(peaks)==len(reference) and np.max(abs(peaks-reference))<=5
print(result["calculated_features"])
fig,axes=plt.subplots(2,1,figsize=(12,6),sharex=True)
axes[0].plot(t,raw); axes[0].set_title("Исходная ЭКГ")
axes[1].plot(t,filtered); axes[1].scatter(t[peaks],filtered[peaks],color="red",label="R-пики")
axes[1].set_title("Отфильтрованная ЭКГ"); axes[1].legend(); axes[1].set_xlabel("Время, с")
for ax in axes: ax.set_ylabel("Амплитуда, мВ"); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(base/"result.png",dpi=180); plt.show()
