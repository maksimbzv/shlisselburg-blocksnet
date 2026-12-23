# Шлиссельбург: доступность и обеспеченность социальной инфраструктурой

Учебное исследование Шлиссельбургского городского поселения Ленинградской области с помощью BlocksNet и IduEdu. Сравниваются существующее положение **S0** и проект **S3**: новые жилые территории, школа, детский сад и пешеходные связи.

При увеличении населения на 4 542 человека доля спроса на школьные места, удовлетворённого в пределах 15 минут ходьбы, выросла с **68,60% до 71,61%**. Для детских садов в пределах 7 минут она снизилась с **27,15% до 26,57%**, хотя в пределах 14 минут выросла на 7,25 процентного пункта.

![Проектные кварталы Шлиссельбурга, жилые территории и образовательные учреждения](output/maps_project/project_layout.png)

## Результаты

| Показатель | S0 | S3 | Изменение |
|---|---:|---:|---:|
| Население, чел. | 13 850 | 18 392 | +4 542 |
| Кварталы | 220 | 275 | +55 |
| Школы / места | 2 / 1 617 | 3 / 2 148 | +1 / +531 |
| Детские сады / места | 4 / 735 | 5 / 977 | +1 / +242 |
| Школы · Pstrong (15 мин) | 68,60% | 71,61% | +3,01 п. п. |
| Школы · Pweak (30 мин) | 95,45% | 95,42% | −0,02 п. п. |
| Детские сады · Pstrong (7 мин) | 27,15% | 26,57% | −0,58 п. п. |
| Детские сады · Pweak (14 мин) | 66,44% | 73,69% | +7,25 п. п. |

**Pstrong** — доля расчётной потребности, обеспеченная местами в пределах основного порога. **Pweak** включает также спрос, удовлетворённый на второй ступени поиска. Изменения рассчитаны до округления. Доли относятся к спросу на места, а не ко всем жителям.

| Существующее положение · S0 | Проект · S3 |
|:---:|:---:|
| ![Школы S0](output/maps/provision_strong_school.png) | ![Школы S3](output/maps_project/provision_strong_school.png) |
| ![Детские сады S0](output/maps/provision_strong_kindergarten.png) | ![Детские сады S3](output/maps_project/provision_strong_kindergarten.png) |

На картах строгой обеспеченности красный означает 0, зелёный — 1, серый — отсутствие расчётного спроса. Границы кварталов изменились: сравнивать строки S0 и S3 по `block_id` нельзя. Общегородская разность отражает совокупный эффект застройки, населения, сети и размещения учреждений.

### Открыть результаты без Python

Скачайте репозиторий через **Code → Download ZIP**, распакуйте и перетащите нужный GeoJSON в QGIS. Для просмотра обеспеченности выберите градуированную символику по `provision_strong_school` или `provision_strong_kindergarten` со шкалой 0–1.

- [Базовые кварталы](output/shlisselburg_blocks.geojson) · [Обеспеченность S0](output/shlisselburg_blocks_provision.geojson) · [Обеспеченность S3](output/shlisselburg_project_provision.geojson)
- [Сводка S0](output/shlisselburg_provision_summary.csv) · [Сравнение S0 и S3](output/shlisselburg_project_comparison.csv) — CSV с разделителем `;` и десятичной запятой.
- [Исходные данные](data/README.md) · [Методика и ограничения](docs/methodology.md) · [Словарь полей](docs/attributes.md)

## Воспроизведение в Windows и VS Code

Использовался Python 3.12.10. Нужны Git, Python 3.12 и расширения **Python** и **Jupyter** для VS Code. В PowerShell:

```powershell
git clone https://github.com/maksimbzv/kigs_blocksnet.git
Set-Location -LiteralPath 'kigs_blocksnet'
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m pip check
code .
```

В каждом ноутбуке выберите **Select Kernel → Python Environments → `.venv\Scripts\python.exe`** и выполните **Run All**. Дождитесь завершающей проверки перед следующим этапом. Закройте открытые в QGIS и Excel выходные файлы перед перезаписью.

| Порядок | Ноутбук | Что формируется |
|---|---|---|
| 1 | [Подготовка кварталов](notebooks/01_blocks_preparation.ipynb) | Зонирование, здания, население и 58 категорий объектов |
| 2 | [Существующее положение](notebooks/02_services_provision.ipynb) | Матрицы времени, распределение мест, доступность 18 типов услуг, карты S0 |
| 3 | [Проектное предложение](notebooks/03_project_provision.ipynb) | Расширенная сеть, расчёт S3, карты и сравнение с S0 |

Для первого запуска после клонирования нужны все три этапа: часть промежуточных слоёв создаётся только при выполнении. Оставьте `FORCE_RECALCULATE = False` и `FORCE_REBUILD_GRAPH = False`. Для пересчёта без загрузки сети измените только первый параметр. Второй переключатель в 02 запрашивает актуальную сеть OpenStreetMap и заменяет локальный снимок, что может изменить результаты. При несовпадении ключа графа сначала проверьте версии библиотек и параметры сети.

Версии прямых зависимостей приведены в [pyproject.toml](pyproject.toml). Для распределения мест используется CBC через PuLP. Полные комплекты карт создаются в `output/maps/` и `output/maps_project/`, диагностика — в `data/processed/`.

## Источники и условия использования

Методическая основа — [BlocksNet](https://github.com/aimclub/blocksnet) и [пример pipeline.ipynb](https://github.com/aimclub/blocksnet/blob/main/examples/pipeline.ipynb). Расчёт сети: [IduEdu](https://github.com/DDonnyy/IduEdu), [OSMnx](https://osmnx.readthedocs.io/) и [NetworkX](https://networkx.org/). Пространственная обработка: [GeoPandas](https://geopandas.org/) и [Shapely](https://shapely.readthedocs.io/).

Данные OpenStreetMap © [участники OpenStreetMap](https://www.openstreetmap.org/copyright), [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Сохранено [уведомление BSD 3-Clause](LICENSE) исходного [учебного шаблона](https://github.com/vasilstar97/python-package-boilerplate). Условия использования геоданных описаны [отдельно](data/README.md).
