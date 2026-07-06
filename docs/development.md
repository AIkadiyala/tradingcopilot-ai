# Development

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## Testing

```bash
pytest tests
```

## Notes

- Keep analysis modules separate from AI decision logic.
- Use `tests/` for unit coverage before adding new features.
