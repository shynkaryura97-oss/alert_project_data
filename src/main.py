import os
from processor import analyze_logs

# Конфигурация
DATA_FILE_PATH = os.path.join(os.getcwd(), 'data', 'alert_project_data.csv')


def main():
    print("--- Запуск Log Processor System ---")

    alerts = analyze_logs(DATA_FILE_PATH)

    if alerts:
        print(f"\nОбнаружено {len(alerts)} ALERTS:")
        for alert in alerts:
            print(f"  [{alert.get('rule_id')}] - {alert.get('message')}")
    else:
        print("\nПроверка завершена. ALERTS не обнаружены.")

    print("\n--- Система завершила работу ---")


if __name__ == '__main__':
    main()