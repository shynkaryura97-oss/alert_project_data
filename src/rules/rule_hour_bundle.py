from .base_rule import BaseAlertRule  # Относительный импорт внутри пакета rules


class MinuteFatalErrorRule(BaseAlertRule):
    """Правило 2.1: Более 10 фатальных ошибок за 1 минуту."""

    def check(self, df: pd.DataFrame) -> list:
        fatal_errors = df[df['severity'] == 'FATAL']

        if fatal_errors.empty:
            return []

        alerts = []
        temp_df = fatal_errors.set_index('date')

        # Считаем количество ошибок в скользящем окне 1 минута (60 секунд)
        error_counts = temp_df.resample('1S').size().rolling(window='60S').sum()

        high_frequency_errors = error_counts[error_counts > 10].dropna()

        for timestamp, count in high_frequency_errors.items():
            alerts.append({
                'rule_id': 'R_1M_FATAL',
                'timestamp': timestamp.isoformat(),
                'message': f"КРИТИЧЕСКИЙ АЛЕРТ: Обнаружено {int(count)} фатальных ошибок за 1 минуту, превышение порога (10)."
            })

        return alerts