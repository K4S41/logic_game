import random

class GamePlay:
    def __init__(self):
        self.attempts_history = []
        self.evaluation_history = []

    def gameplay(self):
        print(f"Welcome in game Logic. You must find {len(evaluator.game_solution)} letters on {gamesetup.number_of_positions} positions.",
              f"You have {gamesetup.last_round} round to finish it.",
              f"Right letter and right position will be evaluated like 'X'. Right letter without position will be evaluated like 'O'.",
              f"Letters {"may" if gamesetup.char_repetition==1 else "cannot"} be repeated.",
              f"Letters {gamesetup.list_of_all_chars} may be found in the solution.")
        
        for round in range(gamesetup.last_round):
            print(f"ROUND {round+1}")
            round_attempt = list(self.enter_attempt())
            end_of_the_game = evaluator.check_win_conditions(round_attempt)

            if end_of_the_game == True:
                print(f"You have win in round {round+1}.")
                break

            self.attempts_history.append(round_attempt)
            evaluation = evaluator.round_evaluate(round_attempt)
            self.evaluation_history.append(evaluation)
            self.print_attempt_and_evaluation()
            if round == gamesetup.last_round-1:
                print(f"You have lose the game. Right solution is {evaluator.game_solution}.")

    def enter_attempt(self):
        attempt = []
        for i in range(gamesetup.number_of_positions):
            is_input_valid = False
            while is_input_valid == False:
                user_input = input(f"Position {i+1}? ").upper()
                is_input_valid = self.validate_attempt(user_input)
                if is_input_valid == True:
                    attempt.append(user_input)
                elif is_input_valid == False:
                    print(f"Input is invalid. Posible chars are {gamesetup.list_of_all_chars}. Try it again.")
        return attempt

    def validate_attempt(self,input_for_validation):
        if input_for_validation in gamesetup.list_of_all_chars:
            return True
        else:
            return False

    def print_attempt_and_evaluation(self):
        ziped_list = list(zip(self.attempts_history, self.evaluation_history))
        for i in range(len(ziped_list)):
            print(f"{i+1}.", ziped_list[i])

    
class GameSetup:

    def __init__(self,max_round = 10, positions = 5, chars = 8, repetition = 0):
        self.last_round = max_round
        self.number_of_positions = positions
        self.number_of_chars = 26 if chars > 26 else chars
        self.list_of_all_chars = [chr(i) for i in range(65,65+self.number_of_chars)]
        self.char_repetition = repetition    
        
    def create_game_solution(self):
        possible_chars = self.list_of_all_chars[:]
        chosen_chars = []
        if gamesetup.char_repetition == 0:
            for _ in range(self.number_of_positions):
                random_item_from_list = random.randint(0,len(possible_chars)-1)
                chosen_chars.append(possible_chars.pop(random_item_from_list))
        elif gamesetup.char_repetition == 1:
            for _ in range(self.number_of_positions):
                random_item_from_list = random.randint(0,len(possible_chars)-1)
                chosen_chars.append(possible_chars[random_item_from_list])
        return chosen_chars
    
class Evaluator:

    def __init__(self):
        self.game_solution = gamesetup.create_game_solution()
    def position_evaluate(self,position,char):
        if gamesetup.char_repetition == 0:
            if char in self.auxilary_list and self.game_solution[position - 1] == char:
                for i in range(len(self.auxilary_list)):
                    if self.auxilary_list[i] == char:
                        self.auxilary_list[i] = "!"
                return "X"
        elif gamesetup.char_repetition == 1:
            if char in self.auxilary_list and self.game_solution[position - 1] == char:
                self.auxilary_list[position - 1] = "!"
                return "X"      

    def char_evaluate(self,char):
        if gamesetup.char_repetition == 0:
            if char in self.game_solution and char in self.auxilary_list:
                for i in range(len(self.auxilary_list)):    
                    if self.auxilary_list[i] == char:
                        self.auxilary_list[i] = "!"
                return "O"
        elif gamesetup.char_repetition == 1:
            if char in self.game_solution and char in self.auxilary_list:
                for i in range(len(self.auxilary_list)):    
                    if self.auxilary_list[i] == char:
                        self.auxilary_list[i] = "!"
                        return "O"

    def round_evaluate(self,round_attempt):
        round_evaluation = []
        self.auxilary_list = round_attempt[:]    

        for index, char in enumerate(round_attempt, start=1):
            result = (self.position_evaluate(index, char))
            if result is not None:
                round_evaluation.append(result)

        for char in set(round_attempt):
            char_solution = sum(1 for i in self.game_solution if char == i)
            char_attempt = sum(1 for i in round_attempt if char == i)
            char_pairs_diff = char_attempt - char_solution
            for i in range(len(self.auxilary_list)):
                if char_pairs_diff > 0 and self.auxilary_list[i] == char:
                    char_pairs_diff -= 1
                    self.auxilary_list[i] = "!"

        for char in round_attempt:
            result2 = self.char_evaluate(char)
            if result2 is not None:
                round_evaluation.append(result2)

        return round_evaluation
    
    def check_win_conditions(self,attempt):
        if attempt == self.game_solution:
            return True

gamesetup = GameSetup(max_round = 10, positions = 6, chars = 10, repetition = 1) # max 26 chars, repetition 0=off 1=on
evaluator = Evaluator()
gameplay = GamePlay()
gameplay.gameplay()
