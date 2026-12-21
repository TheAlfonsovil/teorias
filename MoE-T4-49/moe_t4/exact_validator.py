"""Integer-exact tensor identity checks for both AlphaTensor conventions."""

from .factorization import FactorizationError


def _validate_matrix(matrix, rows: int, columns: int, name: str):
    if len(matrix) != rows or any(len(row) != columns for row in matrix):
        raise FactorizationError(f"{name} rows must have shape {rows}x{columns}")
    if any(type(value) is not int for row in matrix for value in row):
        raise FactorizationError(f"{name} must contain exact integer coefficients")


def verify_bilinear_identity(u, v, w, block_size: int) -> None:
    """Check all tensor coefficients for conventional output C = A @ B."""
    square = block_size * block_size
    if not u or len(u) != len(v):
        raise FactorizationError("U and V must have the same nonzero rank")
    rank = len(u)
    _validate_matrix(u, rank, square, "U")
    _validate_matrix(v, rank, square, "V")
    _validate_matrix(w, square, rank, "W")

    for output_row in range(block_size):
        for output_column in range(block_size):
            output_index = output_row * block_size + output_column
            for a_index in range(square):
                a_row, a_column = divmod(a_index, block_size)
                for b_index in range(square):
                    b_row, b_column = divmod(b_index, block_size)
                    actual = sum(
                        w[output_index][r] * u[r][a_index] * v[r][b_index]
                        for r in range(rank)
                    )
                    expected = int(
                        a_row == output_row
                        and a_column == b_row
                        and b_column == output_column
                    )
                    if actual != expected:
                        raise FactorizationError(
                            "Conventional identity mismatch at "
                            f"C[{output_row},{output_column}], "
                            f"A[{a_row},{a_column}], B[{b_row},{b_column}]: "
                            f"got {actual}, expected {expected}"
                        )


def verify_symmetrized_identity(u, v, w, block_size: int) -> None:
    """Check AlphaTensor's source tensor for A,B -> (A @ B).T."""
    square = block_size * block_size
    if not u or len(u) != square or len(v) != square or len(w) != square:
        raise FactorizationError("Source U, V, and W must each have block_size**2 rows")
    rank = len(u[0])
    if rank == 0:
        raise FactorizationError("Source factorization rank must be nonzero")
    _validate_matrix(u, square, rank, "source U")
    _validate_matrix(v, square, rank, "source V")
    _validate_matrix(w, square, rank, "source W")

    for a_index in range(square):
        i, j = divmod(a_index, block_size)
        for b_index in range(square):
            b_row, k = divmod(b_index, block_size)
            for c_index in range(square):
                c_row, c_column = divmod(c_index, block_size)
                expected = int(j == b_row and k == c_row and i == c_column)
                actual = sum(
                    u[a_index][r] * v[b_index][r] * w[c_index][r]
                    for r in range(rank)
                )
                if actual != expected:
                    raise FactorizationError(
                        "AlphaTensor symmetrized identity mismatch at "
                        f"T[{a_index},{b_index},{c_index}]: "
                        f"got {actual}, expected {expected}"
                    )
