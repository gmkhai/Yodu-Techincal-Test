
class DNAMutation:
    def __init__(self, k: int, data_array: list):
        self.k = k
        self.data_array = data_array


    def handling_k_value(self):
        """
        handling k value with range from 1 until 1.000.000.000

        Raises:
            ValueError: return exception value error

        Returns:
            Boolear: return true if range accepted
        """
        if 1 <= self.k <= 10**5:
            return True
        else:
            raise ValueError('k value out of range')
        
    def handling_string_dna(self):
        """
        Handling string DNA contain T, G, C, A from raw data array
        """
        dna = ['A', 'G', 'C', 'T']
        is_not_dna = []
        data = self.data_array

        # handling len string
        status_handling_string = False
        if 1 <= len(data) <= 10**4:
            status_handling_string = True
        
        # handling character string in array list
        status_not_contain_dna = True
        for i in data:
            if i not in dna:
                is_not_dna.append(i)

        if len(is_not_dna) >= 1:
            status_not_contain_dna = True
        else:
            status_not_contain_dna = False
        
        if status_handling_string and status_not_contain_dna == False:
            return True
        else:
            return False
        
    def result(self):
        """
        result reverse by k value

        Returns:
            str, bool: return string value and status success or not by True and False
        """
        if self.handling_k_value and self.handling_string_dna:
            for i in range(0, self.k):
                self.data_array = self.data_array[::-1]
                data_result = ''.join(self.data_array)
            return data_result, True
        
        else:
            return "Mutation can't show result", False


        

k = 1

# input data
raw_data = 'ACGT'
raw_data_upper = raw_data.upper()

# transform to array list
data  = [ i for i in raw_data ]

# handling constraints and result
dna_mutation= DNAMutation(k=k,  data_array=data)
dna_mutation_result, dna_mutaion_status = dna_mutation.result()

# results
print('Output \t: ', dna_mutation_result)
        
