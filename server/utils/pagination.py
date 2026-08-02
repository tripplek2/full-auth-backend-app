"""
Reusable pagination helper.
"""


def paginate(query, page, per_page):
    """
    Paginate a SQLAlchemy query.

    Args:
        query: SQLAlchemy query object.
        page (int): Current page number.
        per_page (int): Number of records per page.

    Returns:
        Pagination object.
    """

    return query.paginate(
        page=page,
        per_page=per_page,
        error_out=False,
    )