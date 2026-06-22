from database import engine

def log_pipeline_run(
    pipeline_name,
    start_time,
    end_time,
    status,
    rows_loaded,
    error_message=None
):

    query = """
    INSERT INTO etl_audit_log
    (
        PipelineName,
        StartTime,
        EndTime,
        Status,
        RowsLoaded,
        ErrorMessage
    )
    VALUES
    (
        %s,
        %s,
        %s,
        %s,
        %s,
        %s
    )
    """

    with engine.connect() as conn:

        conn.exec_driver_sql(
            query,
            (
                pipeline_name,
                start_time,
                end_time,
                status,
                rows_loaded,
                error_message
            )
        )

        conn.commit()