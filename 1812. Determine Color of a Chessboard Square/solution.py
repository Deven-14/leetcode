class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        cols = { 'a': False, 'b': True, 'c': False, 'd': True, 'e': False, 'f': True, 'g': False, 'h': True}
        col, row = coordinates[0], coordinates[1]
        return cols[col] if int(row) % 2 == 1 else not cols[col]