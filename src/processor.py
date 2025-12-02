import pandas as pd
import importlib
import inspect
import pkgutil

# Относительный импорт: ищет правила внутри текущей папки
from .base_rule import BaseAlertRule


def load_rules():
    rules = []
    # Загружаем модуль rules
    rules_package = importlib.import_module('.rules', package='src')

    for finder, name, ispkg in pkgutil.walk_packages(rules_package.__path__, rules_package.__name__ + '.'):
        module = importlib.import_module(name)
        for class_name, obj in inspect.getmembers(module, inspect.isclass):
            if issubclass(obj, BaseAlertRule) and obj is not BaseAlertRule:
                rules.append(obj())
    return rules


def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    df['date'] = pd.to_datetime(df['date'])
    df.sort_values(by='date', inplace=True)
    return df


def analyze_logs(file_path: str):
    print(f"Загрузка данных из: {file_path}")
    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("Ошибка: Файл данных не найден. Проверьте папку data/.")
        return []

    df = preprocess_data(df)

    active_rules = load_rules()

    all_alerts = []
    print(f"Найдено {len(active_rules)} активных правил для проверки.")

    for rule in active_rules:
        print(f"Проверка правила: {type(rule).__name__}...")
        alerts = rule.check(df.copy())
        if alerts:
            all_alerts.extend(alerts)

    return all_alerts