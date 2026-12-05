# Анализ ЭКГ — REST API, вариант 22
Учебный проект. Фильтр Баттерворта 4-го порядка 0,5–100 Гц, скользящее среднее из 3 отсчетов, R-пики, размах мгновенной ЧСС и среднее абсолютное отклонение амплитуды R от локальной RMS-огибающей энергии. Последняя метрика — выбранная операционализация неоднозначного задания, не клинический стандарт.

## Запуск
Откройте PowerShell в папке проекта.
```powershell
git checkout dev
python -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
.\venv\Scripts\python.exe app.py
```
Откройте http://127.0.0.1:8000/docs, POST /analyze → Try it out → fs=250 → выберите test_data/raw_signal.txt → Execute.
Во втором PowerShell: ` .\venv\Scripts\python.exe test_data/test_client.py `.
Один числовой отсчет на строку TXT/CSV без заголовка; fs > 200 Гц. Ответ: status, fs, raw_signal, filtered_signal, detected_events (индексы от нуля), calculated_features. При недостатке событий соответствующие признаки null.
Тестовый сигнал синтетический, 12 с, 250 Гц, с известными R-пиками. Для генерации: python test_data/generate_signal.py.
