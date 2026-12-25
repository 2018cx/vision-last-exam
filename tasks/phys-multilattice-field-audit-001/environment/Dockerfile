FROM python:3.11-slim
RUN pip install --no-cache-dir numpy==2.2.6 scipy==1.15.3 pillow==11.3.0
WORKDIR /workspace
COPY assets.zip /tmp/vle-assets.zip
RUN python3 -m zipfile -e /tmp/vle-assets.zip /workspace && rm /tmp/vle-assets.zip
CMD ["sleep","infinity"]
