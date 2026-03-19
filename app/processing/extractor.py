import zipfile, io, os

def extract_csv(zip_bytes, date, extract_dir, log):
    os.makedirs(extract_dir, exist_ok=True)

    try:
        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
            for name in zf.namelist():
                if name.lower().startswith("pd") and name.endswith(".csv"):
                    raw = zf.read(name)

                    path = os.path.join(extract_dir, name)
                    with open(path, "wb") as f:
                        f.write(raw)

                    return name, raw
    except Exception as e:
        log.warning(f"Extraction failed: {e}")

    return None, None