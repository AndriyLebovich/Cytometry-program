import flowkit


def read_fcs(file_path, selected_channel=None):
    sample = flowkit.Sample(file_path)

    dataframe = sample.as_dataframe(source="raw")

    numeric_columns = dataframe.select_dtypes(include="number")

    statistics = {}

    for column in numeric_columns.columns:
        series = numeric_columns[column]

        channel_name = (
            column[0]
            if isinstance(column, tuple)
            else column
        )

        statistics[channel_name] = {
            "min": float(series.min()),
            "max": float(series.max()),
            "mean": float(series.mean()),
            "median": float(series.median()),
        }

    result = {
        "file": file_path,
        "events": sample.event_count,
        "channels": sample.pnn_labels,
        "statistics": statistics,
    }

    if selected_channel:
        channel_events = sample.get_channel_events(
            selected_channel,
            source="raw",
            subsample=True,
        )

        result["plot_data"] = [
            float(value)
            for value in channel_events
        ]

    return result


def read_scatter_data(file_path, x_channel, y_channel):
    sample = flowkit.Sample(file_path)

    # Resolve PnN labels through FlowKit: pandas partial MultiIndex selection
    # can return a DataFrame rather than a single channel.
    x_values = sample.get_channel_events(x_channel, source="raw", subsample=True)
    y_values = sample.get_channel_events(y_channel, source="raw", subsample=True)

    points = []

    for x, y in zip(x_values, y_values):
        points.append({
            "x": float(x),
            "y": float(y),
        })

    return {
        "x_channel": x_channel,
        "y_channel": y_channel,
        "points": points,
    }


def apply_rectangular_gate(
    file_path,
    x_channel,
    y_channel,
    x_min,
    x_max,
    y_min,
    y_max,
):
    sample = flowkit.Sample(file_path)

    dataframe = sample.as_dataframe(source="raw")

    # One value per event prevents pandas Series/DataFrame alignment from
    # expanding the gate mask into an event_count by event_count matrix.
    x_values = sample.get_channel_events(x_channel, source="raw")
    y_values = sample.get_channel_events(y_channel, source="raw")

    mask = (
        (x_values >= x_min)
        & (x_values <= x_max)
        & (y_values >= y_min)
        & (y_values <= y_max)
    )

    selected_dataframe = dataframe.loc[mask]

    count = int(mask.sum())
    total = int(len(dataframe))

    percentage = (
        (count / total) * 100
        if total > 0
        else 0
    )

    selected_points = [
        {
            "x": float(x),
            "y": float(y),
        }
        for x, y in zip(
            x_values[mask],
            y_values[mask],
        )
    ]

    selected_events = []

    for _, row in selected_dataframe.iterrows():
        event = {}

        for column in selected_dataframe.columns:
            channel_name = (
                column[0]
                if isinstance(column, tuple)
                else column
            )

            event[channel_name] = float(row[column])

        selected_events.append(event)

    return {
        "count": count,
        "total": total,
        "percentage": percentage,
        "selected_points": selected_points,
        "selected_events": selected_events,
    }


if __name__ == "__main__":
    result = read_fcs("test.fcs")
    print(result)
