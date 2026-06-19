def generate_alert(delay):

    if delay > 30:
        return (
            "🚨 Severe Congestion",
            "Expect major delays. Consider alternate routes."
        )

    elif delay > 15:
        return (
            "⚠ Moderate Traffic",
            "Traffic is building. Leave earlier than usual."
        )

    elif delay > 5:
        return (
            "🚗 Light Traffic",
            "Minor slowdowns expected."
        )

    else:
        return (
            "✅ Smooth Traffic",
            "Road conditions look good. Commute should be smooth."
        )