def main():
    scores_list = get_scores()
    avg = get_average(scores_list)
    print(avg)
#Call Functions here
#Print Average score here
########## Functions ######################
#1)get_scores()
#2)get_average()
#3)drop_lowest_score()
############## get_scores() ###############
#Function input(s):
#Function output(s):
def get_scores():
    scores = []
    while True:
        stu_score =input("Please enter in your test score or q to quit: ")
        if stu_score == "q":
            break
        else:
            scores.append(int(stu_score))
    return scores


#Keep asking the user to enter a score or quit
#If 'q' is entered, break
#If not, add the new score to the score list
# Return score list
############## get_average() ###############
#Function input(s):
#Function output(s):
def get_average(scores_list):
    scores_list = drop_lowest_score(scores_list)
    return sum(scores_list)/len(scores_list)
#Drop the lowest score from score list
#Calculate average of scores
#Return the average of scores
############## drop_lowest_score() ##########
#Function input(s):
#Function output(s):
def drop_lowest_score(scores_list):
    lowest_score = min(scores_list)
    scores_list.remove(lowest_score)
    return scores_list
#Find the lowest score
#Remove the lowest score
#Return the updated list
# Calling main() to run the program
main()
