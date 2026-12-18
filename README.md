# ProgressPal Learning Platform

## Project Overview

A team prototype connecting lesson navigation, quizzes, learning records and retrieval-assisted tutoring. This private review snapshot contains source code only.

## Features

- Organise chapters, units and quiz questions.
- Track study activity and quiz responses.
- Retrieve teaching context for questions and adapt prompts using an engagement heuristic.

## Tech Stack

Django, Python, LangChain, Chroma, BM25, Groq, Keras, OpenCV and JavaScript.

## Project Structure

accounts/ defines users and learning records. learning/ handles lessons, tutoring and quizzes. rag/ contains retrieval services. emotion/ contains preprocessing and engagement scoring. templates/ and static/ provide the interface.

## Installation and Usage

Use an isolated environment for review. The requirements preserve the original package versions with additional imports identified in source. Dependency resolution has not been verified. Set DJANGO_SECRET_KEY locally. Optional Groq integration reads GROQ_API_KEY1 and GROQ_API_KEY2 from the environment.

    python -m pip install -r requirements.txt
    python manage.py check
    python manage.py migrate
    python manage.py runserver 127.0.0.1:8000

Only use synthetic records. Original teaching materials, model weights, indexes, credentials, vendor assets and participant data are omitted. Local model paths and content must be provisioned separately. Keep the camera disabled. Do not deploy this research snapshot.

## Methodology and Architecture

The learning service prepares prompts with retrieved context. The engagement helper smooths a sequence of scores with an exponential moving average. These heuristic labels have not been validated as measures of learning. Registration no longer accepts or writes server credentials.

## Results

A standalone check exercises engagement scoring with synthetic inputs. No outcomes from human participants are reported. Individual team responsibilities remain unspecified.

Use python test_engagement.py for the standalone check. Survey links, cloud folder links and the destructive unit reset command are excluded.

The standalone engagement test passed three synthetic assertions. Full application startup remains unverified.
