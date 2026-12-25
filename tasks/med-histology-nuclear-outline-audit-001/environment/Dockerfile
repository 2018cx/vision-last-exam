FROM python:3.12-slim
RUN pip install --no-cache-dir numpy==2.2.6 scipy==1.15.3 opencv-python-headless==5.1.0.95 pillow==11.3.0
WORKDIR /workspace
COPY assets.zip /tmp/vle-assets.zip
RUN python -m zipfile -e /tmp/vle-assets.zip /workspace && rm /tmp/vle-assets.zip
CMD ["sleep", "infinity"]
