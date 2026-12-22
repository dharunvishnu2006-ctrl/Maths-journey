def chance_alert_is_real(base_rate, catch_rate, silent_rate):
    real_alerts = catch_rate * base_rate
    false_alarms = (1 - silent_rate) * (1 - base_rate)
    return real_alerts / (real_alerts + false_alarms)

for base_rate in [0.002, 0.02, 0.20]:
    answer = chance_alert_is_real(base_rate, 0.95, 0.99)
    print(f"{base_rate:.1%} -> {answer:.4f}")