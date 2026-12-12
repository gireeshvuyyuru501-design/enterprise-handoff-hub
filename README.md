# Customer handoff hub

Simulate a CRM lookup, an approval gate and a service desk handoff. Replay duplicate requests to see idempotency within a batch.

![Dashboard with sample results](screenshot.png)

## Tools

Python 3.11+, Python · Workflow routing, HTML, CSS and vanilla JavaScript. The included data is synthetic.


## Run locally

From this project directory with an activated virtual environment

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python app.py
```

Visit http://127.0.0.1:8000 and edit the JSON input. Select **Run analysis** to recompute the results, or **Reset** to restore the example. Download the result as JSON.

## Docker

```sh
docker build -t enterprise-handoff-hub .
docker run --rm -p 127.0.0.1:8000:8000 enterprise-handoff-hub
```

## Reproduce the experiment

The browser posts JSON to `/run`. The local HTTP handler delegates to `engine.run` and returns a summary, measurements and evidence. Each request runs independently. Use synthetic inputs only. This is a local prototype without authentication.

Try changing the sample as in the second unit test

```python
data['requests'][2][2]=True
```

The expected condition is `result['metrics']['Created']==2`. Inspect the results alongside the implementation in [engine.py](engine.py).

## License

[MIT](LICENSE)
