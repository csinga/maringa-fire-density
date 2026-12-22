# Fire density through the seasons

Maringa-Lopori-Wamba, DR Congo · 2016

Four observation windows show how fire detections shift across a conservation landscape.

I compared MODIS detections in January, June, September to October and December. A two-month observation window has more time to accumulate detections than a single month, so the public example normalizes the density surface by observed days. Cloud cover and repeat passes still affect comparisons.

[![Four fire density maps of the Maringa-Lopori-Wamba landscape in 2016](https://csinga.github.io/previews/maringa.jpg)](https://csinga.github.io/media/maringa.jpg)

[Portfolio study](https://csinga.github.io/projects/maringa/) · [Plate 1](https://csinga.github.io/media/maringa.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

The densest sampled location moves from West in January to East in June. Doubling observation time halves the rate for the same detections.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python seasonal.py
python seasonal.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](seasonal.py) · [Tests](test_seasonal.py)

## How it works

Use a projected coordinate system expressed in kilometres for point detections and evaluation centers. For each window sum a normalized two-dimensional Gaussian kernel at each center. Divide by valid days of observation to obtain detections per square kilometre per observed day. Bandwidth is the Gaussian standard deviation.

## Interpretation and limits

The constant coverage assumption is simplified. Spatially varying cloud cover, satellite revisit periods, masking and edge effects can bias comparisons. A density of detections is distinct from burn severity or area burned.

Author · Cedric Singa
