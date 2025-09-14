def main():
    states = ["Alabama","Alaska","Arizona","Arkansas","California","Colorado",
"Connecticut","Delaware","Florida","Georgia","Hawaii","Idaho","Illinois",
"Indiana","Iowa","Kansas","Kentucky","Louisiana","Maine","Maryland",
"Massachusetts","Michigan","Minnesota","Mississippi","Missouri","Montana",
"Nebraska","Nevada","New Hampshire","New Jersey","New Mexico","New York",
"North Carolina","North Dakota","Ohio","Oklahoma","Oregon","Pennsylvania",
"Rhode Island","South Carolina","South Dakota","Tennessee","Texas","Utah",
"Vermont","Virginia","Washington","West Virginia","Wisconsin","Wyoming"]

    num_letters = int(input("Please enter in the number of letter you wish to search for:"))

    state_len = get_states_by_length(num_letters, states,)
    print(f"Number of states with at least {num_letters} letters: {len(state_len)}")
    for state in state_len:
        print (state)

    state_space = get_states_by_spaces(states)
    print(f"The number of states with spaces: {len(state_space)}")
    for state in state_space:
        print(state)

def get_states_by_length(num_letters, states):
    selcted_states = []
    for state in states:
        state_length = len(state)
        if state_length >= num_letters:
            selcted_states.append(state)
    return selcted_states


def get_states_by_spaces(states):
    spaced_states = []
    for state in states:
        if " " in state:
            spaced_states.append(state)
    return spaced_states

main()
