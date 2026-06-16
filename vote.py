# voting system for school elections
import csv

#func. to dsplay andidates

def display_candidates(candidates):
    print("candidates")
    for index,candidate in enumerate(candidates,start=1):
        print(f"{index}.{candidate}")

#func. for voting

def cast_vote(candidates):
    votes={candidate:0 for candidate in candidates}

    while True:
        display_candidates(candidates)
        try:
            choice=int(input('enter candidate number to vote(0 to finish voting):'))
            if choice ==0:
                break
            if 1<=choice<=len(candidates):
                votes[candidates[choice-1]]+=1
                print(f"you voted for {candidates[choice-1]}!\n")
            else:
                print('invalid choice.please try again.')
        except ValueError:
            print('invalid input.please enter a number.')
    return votes

#func. to display result

def display_results(votes):
    print("\nelection results:")
    for candidate, vote_count in votes.items():
        print(f'{candidate}:{vote_count}votes')

#func. to store votes in csv file
        
def save_result_to_csv(votes,filename='election_results.csv'):
    with open(filename,mode='w',newline="") as file:
        writer=csv.writer(file)
        writer.writerow(['candidate','votes'])
        for candidate,vote_count in votes.items():
            writer.writerow([candidate,vote_count])
        print(f'results saved to {filename}')

#main
        
def main():
    candidates=['aman','pratham','deepak']
    print('welcome to the school election voting system!')
    print('VOTE FOR THE POST OF HEAD BOY')
    votes=cast_vote(candidates)
    display_results(votes)
    save_result_to_csv(votes)
if __name__ == "__main__":
    main()