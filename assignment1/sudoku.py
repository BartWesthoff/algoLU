class Sudoku():
    def __init__(self, size=9):
        self.grid = np.zeros((size, size))
        self.size = size
        
    def __repr__(self):
        # Change this to anything you like, such that you can easily print a Sudoku object.
        sudoku_to_str = ""
        for row in self.grid:
            sudoku_to_str += " ".join([str(int(cell)) for cell in row]) + "\n"
        return sudoku_to_str
    

    def set_grid(self, grid):
        self.grid = grid
        self.size = grid.shape[0]


    def get_row(self, row_id):
        return self.grid[row_id]

    def get_col(self, col_id):
        return self.grid[:, col_id]

    def get_box_index(self, row, col):
        return (row // int(np.sqrt(self.size))) * int(np.sqrt(self.size)) + col // int(np.sqrt(self.size))

    def get_box(self, box_id):
        box_size = int(np.sqrt(self.size))
        row = (box_id // box_size) * box_size
        col = (box_id % box_size) * box_size
        return self.grid[row:row + box_size, col:col + box_size]
    


    @staticmethod
    def is_set_correct(numbers):
        if not numbers.size:
            return True  # An empty set is always correct


        has_correct_range = np.all((numbers >= 0) & (numbers <= numbers.size))
        non_zero_numbers = numbers[numbers != 0]
        # check if non_zero_numbers has duplicates
        has_no_duplicates = len(np.unique(non_zero_numbers)) == len(non_zero_numbers)
        return has_correct_range and has_no_duplicates



    def check_cell(self, row, col):
        if self.grid[row][col] == 0:
            return True
        row_values = self.get_row(row)
        col_values = self.get_col(col)
        box_values = self.get_box(self.get_box_index(row, col)).flatten() # Flatten the box to a 1D array
        # Check if the cell is correct
        return self.is_set_correct(row_values) and self.is_set_correct(col_values) and self.is_set_correct(box_values)
    


    def check_sudoku(self):
        for i in range(self.size):
            if not self.is_set_correct(self.get_row(i)) or not self.is_set_correct(self.get_col(i)) or not self.is_set_correct(self.get_box(i)):
                return False
        return True
    


    def step(self, row=0, col=0, backtracking=False):
        """
        This is a recursive method that completes one step in the exhaustive search algorithm.
        A step should contain at least, filling in one number in the sudoku and calling "next_step" to go to the next step.
        If the current number for this step does not give a correct solution another number should be tried 
        and if no numbers work the previous step should be adjusted.

        This method should work for both backtracking and exhaustive search.
        
        Hint 1: Numbers, that are already filled in should not be overwritten.
        Hint 2: Think about a base case.
        Hint 3: The step method from the previous jupyter notebook cell can be copy-paste here and adjusted for backtracking.
    
        :param col: The current column index.
        :type col: int
        :param row: The current row index.
        :type row: int
        :param backtracking: This determines if backtracking is used, defaults to False.
        :type backtracking: boolean, optional
        :return: This method returns if a correct solution can be found using this step.
        :rtype: boolean
        """
        raise NotImplementedError("You have to implement this method")

    def next_step(self, row, col, backtracking):
        """
        This method calculates the next step in the recursive exhaustive search algorithm.
        This method should only determine which cell should be filled in next.

        This method should work for both backtracking and exhaustive search.
        
        :param col: The current column index.
        :type col: int
        :param row: The current row index.
        :type row: int
        :param backtracking: This determines if backtracking is used, defaults to False.
        :type backtracking: boolean, optional
        :return: This method returns if a correct solution can be found using this next step.
        :rtype: boolean
        """
        raise NotImplementedError("You have to implement this method")
    
    def clean_up(self, row, col):
        """
        This method cleans up the current cell if no solution can be found for this cell.

        This method should work for both backtracking and exhaustive search.
        
        :param col: The current column index.
        :type col: int
        :param row: The current row index.
        :type row: int
        :return: This method returns if a correct solution can be found using this next step.
        :rtype: boolean
        """
        raise NotImplementedError("You have to implement this method")
    
    def solve(self, backtracking=False):
        """
        Solve the sudoku using recursive exhaustive search or backtracking.
        This is done by calling the "step" method, which does one recursive step.
        This can be visualized as a process tree, where "step" completes the functionality of of node.
        
        This method is already implemented and you do not have to do anything here.

        :param backtracking: This determines if backtracking is used, defaults to False.
        :type backtracking: boolean, optional
        :return: This method returns if a correct solution for the whole sudoku was found.
        :rtype: boolean
        """
        return self.step(backtracking=backtracking)