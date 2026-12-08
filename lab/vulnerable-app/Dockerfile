# ⚠️ IMAGEN DELIBERADAMENTE VULNERABLE — solo para laboratorio. No desplegar.
# Mezcla tres ecosistemas para ver cómo Syft/Grype tratan cada uno:
#   - SO: Debian 10 "buster" (EOL) → paquetes dpkg con avisos de la distro
#   - Python: dependencias antiguas instaladas con pip → GitHub Advisories
#   - Java: log4j-core 2.14.1 suelto en /app/lib → Log4Shell (CISA KEV)
FROM python:3.8-slim-buster

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Jar "olvidado" en la imagen: un caso muy real (artefactos de build, plugins…)
ADD https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-core/2.14.1/log4j-core-2.14.1.jar /app/lib/
ADD https://repo1.maven.org/maven2/org/apache/logging/log4j/log4j-api/2.14.1/log4j-api-2.14.1.jar /app/lib/

COPY app.py .
USER nobody
CMD ["python", "app.py"]
