ARG BASE_REGISTRY=docker.io
ARG BASE_IMAGE=python
ARG TAG=3.14-slim-trixie
FROM ${BASE_REGISTRY}/${BASE_IMAGE}:${TAG}

USER 0

# Create a non-root user -> 'default' with uid '1001'
ARG USER="default"
RUN useradd --uid 1001 $USER

# Set the working directory. /opt is the standard area to store applications.
ARG APPNAME=sig-detector
WORKDIR /opt/${APPNAME}
RUN chown -R $USER:$USER /opt/${APPNAME}

# Copy the entire local directory into the container. Change owner & group to 'default' & 'root'
COPY --chown=1001:1001 . .

# Install Python packages
RUN pip install --no-cache-dir pipenv \
 && pipenv sync --system

# Files are not executable when copied. We must add that permission.
RUN chmod +x entrypoint.sh

# Finally, switch to non-root user.
USER $USER

# Launch the app with the ability to accept optional additional arguments.
ENTRYPOINT ["./entrypoint.sh"]
CMD []