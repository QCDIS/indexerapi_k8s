# Use the Alpine-based Python image
#FROM python:3.12.4-alpine
FROM python:3.10-alpine

# Create and set the working directory
RUN mkdir /test
WORKDIR /test
COPY . .


RUN apk update && \
    apk add --no-cache enchant2-dev g++ gcc libc-dev openblas-dev make musl-dev

# Install Python dependencies
#RUN pip install gensim
RUN pip install --upgrade pip setuptools wheel && \
    pip install -r requirements.txt

RUN python -m spacy download en_core_web_sm && \
    python -m spacy download en_core_web_md


#RUN source environment_setup.sh
# Expose port 8000 for the Django application



# Kaggle SETUP

#mkdir -p ~/.config/kaggle
#RUN mkdir -p ~/.config/kaggle
# COPY kaggle.json ~/.config/kaggle/
# COPY kaggle.json /root/.config/kaggle/

# RUN ENV. Variables
# RUN Kaggle
# RUN PYENCHANT


EXPOSE 8000

# Run the Django application on container startup
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]