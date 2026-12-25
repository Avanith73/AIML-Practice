
import numpy as np
import random

ROWS = 5
COLS = 5

START = (0, 0)
GOAL = (4, 4)

OBSTACLES = {
    (1, 1),
    (2, 1),
    (3, 3)
}

ACTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]

# Intended action probabilities
TRANSITIONS = {
    "UP": [
        ("UP", 0.8),
        ("LEFT", 0.1),
        ("RIGHT", 0.1)
    ],
    "DOWN": [
        ("DOWN", 0.8),
        ("LEFT", 0.1),
        ("RIGHT", 0.1)
    ],
    "LEFT": [
        ("LEFT", 0.8),
        ("UP", 0.1),
        ("DOWN", 0.1)
    ],
    "RIGHT": [
        ("RIGHT", 0.8),
        ("UP", 0.1),
        ("DOWN", 0.1)
    ]
}

MOVE = {
    "UP": (-1, 0),
    "DOWN": (1, 0),
    "LEFT": (0, -1),
    "RIGHT": (0, 1)
}


def get_states():
    """Return all non-obstacle states."""
    return [
        (r, c)
        for r in range(ROWS)
        for c in range(COLS)
        if (r, c) not in OBSTACLES
    ]


def is_terminal(state):
    return state == GOAL


def get_next_state(state, action):
    """Deterministic movement helper."""
    dr, dc = MOVE[action]

    nr = state[0] + dr
    nc = state[1] + dc

    next_state = (nr, nc)

    if (nr < 0 or nr >= ROWS or
        nc < 0 or nc >= COLS or
        next_state in OBSTACLES):
        return state

    return next_state


def get_reward(state, action, next_state):
    if next_state == state:
        return -2

    if next_state == GOAL:
        return 20

    return -1


def get_transitions(state, action):
    """
    Returns a list of:
        (probability, next_state, reward)
    """
    if is_terminal(state):
        return []

    result = []

    for actual_action, probability in TRANSITIONS[action]:
        next_state = get_next_state(state, actual_action)
        reward = get_reward(state, action, next_state)

        result.append(
            (probability, next_state, reward)
        )

    return result


# ==================================================
# TASK 1: Bellman Expectation Equation
# ==================================================

def q_value(state, action, V, gamma):
    """
    Calculate expected utility of taking action
    in state, assuming future values V.

    Q(s,a) = sum P(s'|s,a) *
             [R(s,a,s') + gamma * V(s')]
    """
    sum=0
    for transition in get_transitions(state,action):
        sum+=transition[0]*(transition[2]+gamma*V[transition[1]])
    return sum
    # TODO


# ==================================================
# TASK 2: Policy Evaluation
# ==================================================

def policy_evaluation(policy, gamma=0.9,
                      theta=1e-6):
    """
    Given a policy mapping states to actions,
    calculate its state-value function.

    Return:
        V: dictionary mapping state -> value
    """
    states = get_states()
    V = {s: 0.0 for s in states}

    # TODO:
    # Iteratively update V using Bellman expectation.
    # Stop when maximum change < theta.
    
    while True:
        max_change=-float('inf')
        V_new={}
        for state in states:
            new_q=q_value(state,policy[state],V,gamma)
            V_new[state]=new_q
            if(abs(V[state]-V_new[state])>max_change):max_change=abs(V[state]-V_new[state])
        V=V_new
        if(max_change<theta):return V


    return 


# ==================================================
# TASK 3: Policy Improvement
# ==================================================

def policy_improvement(V, gamma=0.9):
    """
    Given a value function, find a greedy policy.

    Return:
        policy: dictionary mapping state -> action
    """
    policy = {}
    states=get_states()

    # TODO:
    # For every non-terminal state:
    # Find the action with maximum q_value.
    for state in states:
        if is_terminal(state):continue
        max_q=-float('inf')
        max_action=None
        for action in ACTIONS:
            new_q=q_value(state,action,V,gamma)
            if(new_q>max_q):
                max_q=new_q
                max_action=action
        policy[state]=max_action

    return policy


# ==================================================
# TASK 4: Policy Iteration
# ==================================================

def policy_iteration(gamma=0.9):
    """
    Alternate policy evaluation and improvement
    until the policy stops changing.

    Return:
        policy, V
    """

    states = get_states()

    policy = {
        s: random.choice(ACTIONS)
        for s in states
        if not is_terminal(s)
    }

    # TODO:
    # 1. Evaluate current policy.
    # 2. Improve policy.
    # 3. Check whether policy changed.
    # 4. Repeat until stable.
    while True:
        new_policy={}
        V=policy_evaluation(policy,gamma)
        new_policy=policy_improvement(V,gamma)
        changed=False
        for state in states:
            if(new_policy[state]!=policy[state]):
                changed=True
                break
        if changed:policy=new_policy
        else:
           return new_policy,policy_evaluation(new_policy,gamma)


    


# ==================================================
# TASK 5: Value Iteration
# ==================================================

def value_iteration(gamma=0.9, theta=1e-6):
    """
    Find optimal state-value function using
    Bellman optimality updates.

    Return:
        V, policy
    """

    states = get_states()

    V = {s: 0.0 for s in states}

    # TODO:
    # Update every non-terminal state's value:
    #
    # V(s) = max_a Q(s,a)
    #
    # Continue until convergence.
    # Extract greedy policy afterward.
    while True:
      max_change=-float('inf')
      V_new={}
      for state in states:
        if(is_terminal(state)):
            V_new[state]=0
            continue
        max_q=-float('inf')
        for action in ACTIONS:
            new_q=q_value(state,action,V,gamma)
            if(new_q>max_q):max_q=new_q
        V_new[state]=max_q
        if(abs(V[state]-V_new[state])>max_change):max_change=abs(V[state]-V_new[state])

      V=V_new
      if(max_change<theta):return V,policy_improvement(V,gamma)

# ==================================================
# TASK 6: Simulate a policy
# ==================================================

def simulate(policy, max_steps=100):
    """
    Execute a policy in the stochastic environment.

    Sample the actual outcome of each action.

    Return:
        path, total_reward
    """

    state = START
    path = [state]
    total_reward = 0

    # TODO:
    # 1. Get action from policy[state].
    # 2. Sample actual action using TRANSITIONS.
    # 3. Get next state and reward.
    # 4. Update state, path and total reward.
    # 5. Stop at goal or max_steps.
    for step in range(max_steps):
        action=policy[state]
        actual_action=random.choices([x[0] for x in TRANSITIONS[action]],weights=[x[1] for x in TRANSITIONS[action]],k=1)[0]
        next_state=get_next_state(state,actual_action)
        total_reward+=get_reward(state,action,next_state)
        state=next_state
        path+=[state]
        if state==GOAL:break

    return path, total_reward


# ==================================================
# TESTING
# ==================================================

if __name__ == "__main__":

    V, policy = value_iteration()

    print("Optimal Value Function:")
    for r in range(ROWS):
        for c in range(COLS):
            state = (r, c)

            if state in OBSTACLES:
                print("  ###  ", end="")
            elif state == GOAL:
                print(" GOAL  ", end="")
            else:
                print(f"{V[state]:6.2f}", end=" ")

        print()

    print("\nOptimal Policy:")

    symbols = {
        "UP": "↑",
        "DOWN": "↓",
        "LEFT": "←",
        "RIGHT": "→"
    }

    for r in range(ROWS):
        for c in range(COLS):
            state = (r, c)

            if state in OBSTACLES:
                print(" # ", end="")
            elif state == GOAL:
                print(" G ", end="")
            elif state == START:
                print(" S ", end="")
            else:
                print(f" {symbols[policy[state]]} ", end="")

        print()

    path, reward = simulate(policy)

    print("\nSimulation:")
    print("Path:", path)
    print("Total reward:", reward)
