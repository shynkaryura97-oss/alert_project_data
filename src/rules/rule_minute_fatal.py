from .base_rule import BaseAlertRule

class MinuteFatalErrorRule(BaseAlertRule):

    def check(self, df: pd.DataFrame) -> list:
        fatal_errors = df[df['severity'] == 'FATAL']

        if fatal_errors.empty:
            return []

        alerts = []

        # Индексация по дате
        temp_df = fatal_errors.set_index('date')

        # Resample('1S') - группировка по секундам, .rolling(window='60S') - скользящее окно 1 минута
        error_counts = temp_df.resample('1S').size().rolling(window='60S').sum()

        # Ищем окна, где счетчик превысил 10
        high_frequency_errors = error_counts[error_counts > 10].dropna()

        for timestamp, count in high_frequency_errors.items():
            alerts.append({
                'rule_id': 'R_1M_FATAL',
                'timestamp': timestamp.isoformat(),
                'message': f"КРИТИЧЕСКИЙ АЛЕРТ: Обнаружено {int(count)} фатальных ошибок за 1 минуту, превышение порога (10)."
            })

        return alerts