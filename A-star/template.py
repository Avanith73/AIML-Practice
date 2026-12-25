import heapq
import json
from typing import List, Tuple

def check_valid(
    state: list, max_missionaries: int, max_cannibals: int
) -> bool:  # 10 marks
    """
    Graded
    Check if a state is valid. State format: [m_left, c_left, boat_position].
    """
    m_left=state[0]
    c_left=state[1]
    m_right=max_missionaries-m_left
    c_right=max_cannibals-c_left
    left_violation=c_left>m_left and m_left!=0
    right_violation=c_right>m_right and m_right!=0

    if(m_left>max_missionaries or c_left>max_cannibals or m_left<0 or c_left<0 or not(state[2]==0 or state[2]==1) or left_violation or right_violation):
        return False
    return True
    raise ValueError("check_valid not implemented")


def get_neighbours(
    state: list, max_missionaries: int, max_cannibals: int
) -> List[list]:  # 10 marks
    """
    Graded
    Generate all valid neighbouring states.
    """
    ret=[]
    m_left=state[0]
    c_left=state[1]
    m_right=max_missionaries-m_left
    c_right=max_cannibals-c_left

    left_list=[[m_left-1,c_left,0],[m_left,c_left-1,0],[m_left-2,c_left,0],[m_left,c_left-2,0],[m_left-1,c_left-1,0],[m_left-3,c_left,0],[m_left-2,c_left-1,0],[m_left-1,c_left-2,0],[m_left,c_left-3,0]]
    right_list=[[m_left+1,c_left,1],[m_left,c_left+1,1],[m_left+2,c_left,1],[m_left,c_left+2,1],[m_left+1,c_left+1,1],[m_left+3,c_left,1],[m_left+2,c_left+1,1],[m_left+1,c_left+2,1],[m_left,c_left+3,1]]

    if state[2]==1:#left
         for x in left_list: 
            if check_valid(x,max_missionaries,max_cannibals):ret.append(x)

    if state[2]==0:#right
         for x in right_list: 
            if check_valid(x,max_missionaries,max_cannibals):ret.append(x)

    return ret
    raise ValueError("get_neighbours not implemented")


def gstar(state: list, new_state: list) -> int:  # 5 marks
    """
    Graded
    The weight of the edge between state and new_state, this is the number of people on the boat.
    """

    return abs(state[0]-new_state[0])+abs(state[1]-new_state[1])
    raise ValueError("gstar not implemented")


def h1(state: list) -> int:  # 3 marks
    """
    Graded
    h1 is the number of people on the left bank.
    """

    return state[0]+state[1]
    raise ValueError("h1 not implemented")

def h2(state: list) -> int:  # 3 marks
    """
    Graded
    h2 is the number of missionaries on the left bank. 
    """
    return state[0]
    raise ValueError("h2 not implemented")


def h3(state: list) -> int:  # 3 marks
    """
    Graded
    h3 is the number of cannibals on the left bank.
    """

    return state[1]
    raise ValueError("h3 not implemented")


def h4(state: list) -> int:  # 3 marks
    """
    Graded
    Weights of missionaries is higher than cannibals.
    h4 = missionaries_left * 1.5 + cannibals_left
    """
    return state[0]*1.5 + state[1]
    raise ValueError("h4 not implemented")


def h5(state: list) -> int:  # 3 marks
    """
    Graded
    Weights of missionaries is lower than cannibals.
    h5 = missionaries_left + cannibals_left*1.5
    """

    return state[0] + 1.5*state[1]
    raise ValueError("h5 not implemented")


def astar_h1(
    init_state: list, final_state: list, max_missionaries: int, max_cannibals: int
) -> Tuple[List[list], bool]:  # 28 marks
    """
    Graded
    Implement A* with h1 heuristic.
    This function must return path obtained and a boolean which says if the heuristic chosen satisfes Monotone restriction property while exploring or not.
    """
    monotone=True
    fringe=[(0+h1(init_state),[init_state],init_state)] #f
    heapq.heapify(fringe)
    dist={}
    dist[tuple(init_state)]=0

    while True:
        if not fringe : return ([],monotone)
        curr=heapq.heappop(fringe)
        if(curr[0]-h1(curr[2])>dist[tuple(curr[2])]) : continue
        if(curr[2]==final_state): return (curr[1],monotone)
        else:
            for x in get_neighbours(curr[2],max_missionaries,max_cannibals):
                if(not h1(curr[2])-h1(x)<=gstar(curr[2],x)):monotone=False
                if(not tuple(x) in dist or curr[0]-h1(curr[2])+gstar(curr[2],x)<dist[tuple(x)]):
                    heapq.heappush(fringe,(curr[0]-h1(curr[2])+gstar(curr[2],x)+h1(x),curr[1]+[x],x))
                    dist[tuple(x)]=curr[0]-h1(curr[2])+gstar(curr[2],x)

    
    raise ValueError("astar_h1 not implemented")


def astar_h2(
    init_state: list, final_state: list, max_missionaries: int, max_cannibals: int
) -> Tuple[List[list], bool]:

    monotone = True
    fringe = [(h2(init_state), [init_state], init_state)]
    heapq.heapify(fringe)
    dist = {tuple(init_state): 0}

    while True:
        if not fringe:
            return ([], monotone)

        curr = heapq.heappop(fringe)

        if curr[0] - h2(curr[2]) > dist[tuple(curr[2])]:
            continue

        if curr[2] == final_state:
            return (curr[1], monotone)

        for x in get_neighbours(curr[2], max_missionaries, max_cannibals):
            if not h2(curr[2]) - h2(x) <= gstar(curr[2], x):
                monotone = False

            if tuple(x) not in dist or curr[0] - h2(curr[2]) + gstar(curr[2], x) < dist[tuple(x)]:
                heapq.heappush(fringe, (
                    curr[0] - h2(curr[2]) + gstar(curr[2], x) + h2(x),
                    curr[1] + [x],
                    x
                ))
                dist[tuple(x)] = curr[0] - h2(curr[2]) + gstar(curr[2], x)


def astar_h3(
    init_state: list, final_state: list, max_missionaries: int, max_cannibals: int
) -> Tuple[List[list], bool]:

    monotone = True
    fringe = [(h3(init_state), [init_state], init_state)]
    heapq.heapify(fringe)
    dist = {tuple(init_state): 0}

    while True:
        if not fringe:
            return ([], monotone)

        curr = heapq.heappop(fringe)

        if curr[0] - h3(curr[2]) > dist[tuple(curr[2])]:
            continue

        if curr[2] == final_state:
            return (curr[1], monotone)

        for x in get_neighbours(curr[2], max_missionaries, max_cannibals):
            if not h3(curr[2]) - h3(x) <= gstar(curr[2], x):
                monotone = False

            if tuple(x) not in dist or curr[0] - h3(curr[2]) + gstar(curr[2], x) < dist[tuple(x)]:
                heapq.heappush(fringe, (
                    curr[0] - h3(curr[2]) + gstar(curr[2], x) + h3(x),
                    curr[1] + [x],
                    x
                ))
                dist[tuple(x)] = curr[0] - h3(curr[2]) + gstar(curr[2], x)

def astar_h4(
    init_state: list, final_state: list, max_missionaries: int, max_cannibals: int
) -> Tuple[List[list], bool]:

    monotone = True
    fringe = [(h4(init_state), [init_state], init_state)]
    heapq.heapify(fringe)
    dist = {tuple(init_state): 0}

    while True:
        if not fringe:
            return ([], monotone)

        curr = heapq.heappop(fringe)

        if curr[0] - h4(curr[2]) > dist[tuple(curr[2])]:
            continue

        if curr[2] == final_state:
            return (curr[1], monotone)

        for x in get_neighbours(curr[2], max_missionaries, max_cannibals):
            if not h4(curr[2]) - h4(x) <= gstar(curr[2], x):
                monotone = False

            if tuple(x) not in dist or curr[0] - h4(curr[2]) + gstar(curr[2], x) < dist[tuple(x)]:
                heapq.heappush(fringe, (
                    curr[0] - h4(curr[2]) + gstar(curr[2], x) + h4(x),
                    curr[1] + [x],
                    x
                ))
                dist[tuple(x)] = curr[0] - h4(curr[2]) + gstar(curr[2], x)


def astar_h5(
    init_state: list, final_state: list, max_missionaries: int, max_cannibals: int
) -> Tuple[List[list], bool]:

    monotone = True
    fringe = [(h5(init_state), [init_state], init_state)]
    heapq.heapify(fringe)
    dist = {tuple(init_state): 0}

    while True:
        if not fringe:
            return ([], monotone)

        curr = heapq.heappop(fringe)

        if curr[0] - h5(curr[2]) > dist[tuple(curr[2])]:
            continue

        if curr[2] == final_state:
            return (curr[1], monotone)

        for x in get_neighbours(curr[2], max_missionaries, max_cannibals):
            if not h5(curr[2]) - h5(x) <= gstar(curr[2], x):
                monotone = False

            if tuple(x) not in dist or curr[0] - h5(curr[2]) + gstar(curr[2], x) < dist[tuple(x)]:
                heapq.heappush(fringe, (
                    curr[0] - h5(curr[2]) + gstar(curr[2], x) + h5(x),
                    curr[1] + [x],
                    x
                ))
                dist[tuple(x)] = curr[0] - h5(curr[2]) + gstar(curr[2], x)


def print_solution(solution: List[list],max_mis,max_can):
    """
    Prints the solution path. 
    """
    if not solution:
        print("No solution exists for the given parameters.")
        return
        
    print("\nSolution found! Number of steps:", len(solution) - 1)
    print("\nLeft Bank" + " "*20 + "Right Bank")
    print("-" * 50)
    
    for state in solution:
        if state[-1]:
            boat_display = "(B) " + " "*15
        else:
            boat_display = " "*15 + "(B) "
            
        print(f"M: {state[0]}, C: {state[1]}  {boat_display}" 
              f"M: {max_mis-state[0]}, C: {max_can-state[1]}")


def print_mon(ism: bool):
    """
    Prints if the heuristic function is monotone or not.
    """
    if ism:
        print("-" * 10)
        print("|Monotone|")
        print("-" * 10)
    else:
        print("-" * 14)
        print("|Not Monotone|")
        print("-" * 14)


def main():
    try:
        testcases = [{"m": 3, "c": 3}]

        for case in testcases:
            max_missionaries = case["m"]
            max_cannibals = case["c"]
            
            init_state = [max_missionaries, max_cannibals, 1] #initial state 
            final_state = [0, 0, 0] # final state
            
            if not check_valid(init_state, max_missionaries, max_cannibals):
                print(f"Invalid initial state for case: {case}")
                continue
                
            path_h1,ism1 = astar_h1(init_state, final_state, max_missionaries, max_cannibals)
            path_h2,ism2 = astar_h2(init_state, final_state, max_missionaries, max_cannibals)
            path_h3,ism3 = astar_h3(init_state, final_state, max_missionaries, max_cannibals)
            path_h4,ism4 = astar_h4(init_state, final_state, max_missionaries, max_cannibals)
            path_h5,ism5 = astar_h5(init_state, final_state, max_missionaries, max_cannibals)
            print_solution(path_h1,max_missionaries,max_cannibals)
            print_mon(ism1)
            print("-"*50)
            print_solution(path_h2,max_missionaries,max_cannibals)
            print_mon(ism2)
            print("-"*50)
            print_solution(path_h3,max_missionaries,max_cannibals)
            print_mon(ism3)
            print("-"*50)
            print_solution(path_h4,max_missionaries,max_cannibals)
            print_mon(ism4)
            print("-"*50)
            print_solution(path_h5,max_missionaries,max_cannibals)
            print_mon(ism5)
            print("="*50)

    except KeyError as e:
        print(f"Missing required key in test case: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
