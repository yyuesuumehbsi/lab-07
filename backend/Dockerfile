FROM python:3.12

WORKDIR /app

# Ставим pdm, так как в базовом образе python его нет
RUN pip install --no-cache-dir pdm

# Копируем файлы pdm (README.md нужен, так как он указан в pyproject.toml)
COPY pyproject.toml pdm.lock README.md ./

# Копируем исходный код
COPY src ./src

# Устанавливаем зависимости и само приложение в .venv
RUN pdm install --prod

# Добавляем виртуальное окружение pdm в PATH
ENV PATH="/app/.venv/bin:$PATH"

EXPOSE 8080

ENTRYPOINT ["python3", "-m", "user_backend"]    