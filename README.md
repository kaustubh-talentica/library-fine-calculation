## Instructions to Run Tests

1. Activate your virtual environment:

``` bash
.venv\Scripts\activate
```

2.  Run all tests using pytest:

``` bash
pytest
```

------------------------------------------------------------------------

## Coverage Report Command

The following command is used to generate the coverage report:

``` bash
pytest --cov=main --cov-report=term-missing
```

------------------------------------------------------------------------

## Coverage Report

    platform win32 -- Python 3.10.9, pytest-9.0.2
    collected 9 items

    test_main.py ......... [100%]

    Name      Stmts   Miss  Cover
    ---------------------------------------
    main.py      13      0   100%
    ---------------------------------------
    TOTAL        13      0   100%

    9 passed in 0.19s

------------------------------------------------------------------------

## Summary

-   All test cases are passing \
-   Test coverage is **100%** \
