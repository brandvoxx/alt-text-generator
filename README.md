# Alt Text Generator

A small Streamlit app that writes alt text for an image with an OpenAI vision model (`gpt-4o-mini`). Upload a PNG, JPG or GIF and copy the description it returns.

## Run it

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="your-key"
streamlit run app.py
```

On Windows PowerShell, set the key with `$env:OPENAI_API_KEY = "your-key"`.

## How it works

1. The app encodes the uploaded image as base64.
2. It sends the image to the OpenAI Chat Completions API with a prompt that asks for detailed alt text.
3. The result appears in a text box you can copy.

The app does not save images or results.

## License

MIT. See [LICENSE](LICENSE).
