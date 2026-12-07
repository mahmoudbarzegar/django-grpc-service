import logging
import time

logger = logging.getLogger("slow_queries")

THRESHOLD_MS = 500


def slow_query_logger(execute, sql, params, many, context):
    start = time.monotonic()
    try:
        return execute(sql, params, many, context)
    finally:
        duration_ms = (time.monotonic() - start) * 1000
        if duration_ms > THRESHOLD_MS:
            logger.warning(
                "Slow query detected",
                extra={
                    "sql": sql,
                    "params": params,
                    "execution_time_ms": round(duration_ms, 2),
                    "alias": context["connection"].alias,
                },
            )
