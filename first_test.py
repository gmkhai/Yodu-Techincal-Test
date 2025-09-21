class SubarrayPair:
    def __init__(self, k: int, n: int, array_data: list):
        self.k = k
        self.n = n
        self.array_data = array_data

    def handling_n_value(self):
        """
        Handling range n value

        Args:
            n (int): len array data after split from raw data with type str
        """
        if 2 <= self.n <= (10 ** 5):
            return True
        
        else:
            raise ValueError('n value out of range')
        

    def handling_list_value(self):
        """
        Handling real value from array list

        Args:
            array_data (list): array from request
        """

        # check array is number or not
        is_contain_not_number = []
        is_contain_lower_than_1 = []
        for i in self.array_data:
            if i.isnumeric():
                if int(i) < 1 or int(i) > 10**9:
                    is_contain_lower_than_1 = i
            else:
                is_contain_not_number.append(i)

        if len(is_contain_not_number) == 0 and len(is_contain_lower_than_1) == 0:
            return True
        elif len(is_contain_lower_than_1) >= 1:
            return False
        else:
            return False
        

    def handling_k_value(self):
        """
        handling k value with range from 1 until 1.000.000.000

        Raises:
            ValueError: return exception value error

        Returns:
            Boolear: return true if range accepted
        """
        if 1 <= self.k <= 10**9:
            return True
        else:
            raise ValueError('k value out of range')
        
    def result(self):
        """
        Result for couple value
        """
        status_handling_n = self.handling_n_value()
        status_handling_k = self.handling_n_value()
        status_handling_list = self.handling_list_value()

        data_couple = []
        if status_handling_k and status_handling_n and status_handling_list:
            for i in range(0, self.n):
                for j in range(0, self.n):
                    sum_data = int(self.array_data[i]) + int(self.array_data[j])
                    if i < j and sum_data > self.k:
                        data_couple.append([i,j])
        
            return str(len(data_couple))
        
        else:
            return 'Sorry result not found, because have error from value'
        

# input data
raw_data = '1 2 4 6 8'
data = raw_data.split(' ')
n = len(data)
k = 7


# class for handling constraint from input data
object_pair = SubarrayPair(k, n, data)
object_pair.result()

# result
print(object_pair.result())

