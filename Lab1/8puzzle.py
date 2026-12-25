import numpy as np
from collections import deque
import heapq
from typing import List, Tuple, Set, Dict
"""
Do not import any other package unless allowed by te TAs in charge of the lab.
Do not change the name of any of the functions below.
"""

def transform(move : str, initial : np.ndarray):
    board=initial.copy()
    r,c=np.where(initial==0)[0][0],np.where(initial==0)[1][0]
    rows,cols=board.shape
    if(move=='U') and r>0:
        board[r,c],board[r-1,c]=board[r-1,c],board[r,c]
    elif(move=='D') and r<rows-1:
        board[r,c],board[r+1,c]=board[r+1,c],board[r,c]
    elif(move=='R') and c<cols-1:
        board[r,c],board[r,c+1]=board[r,c+1],board[r,c]
    elif(move=='L') and c>0:
        board[r,c],board[r,c-1]=board[r,c-1],board[r,c]

    return board

    
def bfs(initial: np.ndarray, goal: np.ndarray) -> Tuple[List[str], int]:
    """
    Implement Breadth-First Search algorithm to solve 8-puzzle problem.
    
    Args:
        initial (np.ndarray): Initial state of the puzzle as a 3x3 numpy array.
                            Example: np.array([[1, 2, 3], [4, 0, 5], [6, 7, 8]])
                            where 0 represents the blank space
        goal (np.ndarray): Goal state of the puzzle as a 3x3 numpy array.
                          Example: np.array([[1, 2, 3], [4, 5, 6], [7, 8, 0]])
    
    Returns:
        Tuple[List[str], int]: A tuple containing:
            - List of moves to reach the goal state. Each move is represented as
              'U' (up), 'D' (down), 'L' (left), or 'R' (right), indicating how
              the blank space should move
            - Number of nodes expanded during the search

    Example return value:
        (['R', 'D', 'R'], 12) # Means blank moved right, down, right; 12 nodes were expanded
              
    """
    # TODO: Implement this function
    count=0
    fringe=[(0,[],initial)]
    heapq.heapify(fringe)
    visited=set()
    visited.add(tuple(initial.flatten()))

    while True:
        if(len(fringe)==0): return ([],count)
        curr=heapq.heappop(fringe)
        count+=1
        if(np.array_equal(curr[2],goal)):return (curr[1],count)
        else:
            for x in ['U','D','L','R']:
             transformed=transform(x,curr[2])
             if(not tuple(transformed.flatten()) in visited):
              heapq.heappush(fringe,(curr[0]+1,curr[1]+[x],transformed)) 
              visited.add(tuple(transformed.flatten()))

    pass

def dfs(initial: np.ndarray, goal: np.ndarray) -> Tuple[List[str], int]:
    """
    Implement Depth-First Search algorithm to solve 8-puzzle problem.
    
    Args:
        initial (np.ndarray): Initial state of the puzzle as a 3x3 numpy array
        goal (np.ndarray): Goal state of the puzzle as a 3x3 numpy array
    
    Returns:
        Tuple[List[str], int]: A tuple containing:
            - List of moves to reach the goal state
            - Number of nodes expanded during the search
    """
    # TODO: Implement this function
    count=0
    fringe=[(0,[],initial)]
    heapq.heapify_max(fringe)
    visited=set()
    visited.add(tuple(initial.flatten()))

    while True:
        if(len(fringe)==0): return ([],count,0)
        curr=heapq.heappop_max(fringe)
        count+=1
        if(np.array_equal(curr[2],goal)):return (curr[1],count)
        else:
            for x in ['U','D','L','R']:
             transformed=transform(x,curr[2])
             if(not tuple(transformed.flatten()) in visited):
              heapq.heappush_max(fringe,(curr[0]+1,curr[1]+[x],transformed)) 
              visited.add(tuple(transformed.flatten()))
    pass

def dijkstra(initial: np.ndarray, goal: np.ndarray) -> Tuple[List[str], int, int]:
    """
    Implement Dijkstra's algorithm to solve 8-puzzle problem.
    
    Args:
        initial (np.ndarray): Initial state of the puzzle as a 3x3 numpy array
        goal (np.ndarray): Goal state of the puzzle as a 3x3 numpy array
    
    Returns:
        Tuple[List[str], int, int]: A tuple containing:
            - List of moves to reach the goal state
            - Number of nodes expanded during the search
            - Total cost of the path for transforming initial into goal configuration
            
    """
    # TODO: Implement this function
    count=0
    fringe=[(0,[],initial)]
    heapq.heapify(fringe)
    dist={}
    dist[tuple(initial.flatten())]=0
    
    while True:
            if(len(fringe)==0): return ([],count,0)
            curr=heapq.heappop(fringe)
            if(tuple(curr[2].flatten()) in dist and curr[0]>dist[tuple(curr[2].flatten())]):continue
            count+=1
            if(np.array_equal(curr[2],goal)):return (curr[1],count,curr[0])
            else:
                for x in ['U','D','L','R']:
                 transformed=transform(x,curr[2])
                 if(not tuple(transformed.flatten()) in dist or curr[0]+1<dist[tuple(transformed.flatten())]):
                  heapq.heappush(fringe,(curr[0]+1,curr[1]+[x],transformed)) 
                  dist[tuple(transformed.flatten())]=curr[0]+1

    pass

def heuristic_1(board : np.ndarray, goal: np.ndarray) -> int:
   heu=0
   for indices,elem in np.ndenumerate(goal):
      if(not elem==0 and not board[indices[0],indices[1]] == elem):heu+=1
   return heu
   
def astar_dt(initial: np.ndarray, goal: np.ndarray) -> Tuple[List[str], int, int]:
    """
    Implement A* Search with Displaced Tiles heuristic to solve 8-puzzle problem.
    
    Args:
        initial (np.ndarray): Initial state of the puzzle as a 3x3 numpy array
        goal (np.ndarray): Goal state of the puzzle as a 3x3 numpy array
    
    Returns:
        Tuple[List[str], int, int]: A tuple containing:
            - List of moves to reach the goal state
            - Number of nodes expanded during the search
            - Total cost of the path for transforming initial into goal configuration
              
    
    """
    # TODO: Implement this function
    count=0
    fringe=[(0+heuristic_1(initial,goal),[],initial)]
    heapq.heapify(fringe)
    dist={}
    dist[tuple(initial.flatten())]=0
    
    while True:
            if(len(fringe)==0): return ([],count,0)
            curr=heapq.heappop(fringe)
            if(tuple(curr[2].flatten()) in dist and curr[0]>dist[tuple(curr[2].flatten())]+heuristic_1(curr[2],goal)):continue
            count+=1
            if(np.array_equal(curr[2],goal)):return (curr[1],count,curr[0])
            else:
                for x in ['U','D','L','R']:
                 transformed=transform(x,curr[2])
                 if(not tuple(transformed.flatten()) in dist or curr[0]-heuristic_1(curr[2],goal)+1<dist[tuple(transformed.flatten())]):
                  heapq.heappush(fringe,(curr[0]+1-heuristic_1(curr[2],goal)+heuristic_1(transformed,goal),curr[1]+[x],transformed)) 
                  dist[tuple(transformed.flatten())]=curr[0]-heuristic_1(curr[2],goal)+1

    pass

def heuristic_2(board : np.ndarray, goal: np.ndarray) -> int:
   heu=0
   for indices,elem in np.ndenumerate(goal):
      if(not elem==0):
        r,c=np.where(board==elem)[0][0],np.where(board==elem)[1][0]
        heu+=abs(r-indices[0])+abs(c-indices[1])
   return heu

def astar_md(initial: np.ndarray, goal: np.ndarray) -> Tuple[List[str], int, int]:
    """
    Implement A* Search with Manhattan Distance heuristic to solve 8-puzzle problem.
    
    Args:
        initial (np.ndarray): Initial state of the puzzle as a 3x3 numpy array
        goal (np.ndarray): Goal state of the puzzle as a 3x3 numpy array
    
    Returns:
        Tuple[List[str], int, int]: A tuple containing:
            - List of moves to reach the goal state
            - Number of nodes expanded during the search
            - Total cost of the path for transforming initial into goal configuration
    """
    # TODO: Implement this function
    count=0
    fringe=[(0+heuristic_2(initial,goal),[],initial)]
    heapq.heapify(fringe)
    dist={}
    dist[tuple(initial.flatten())]=0
    
    while True:
            if(len(fringe)==0): return ([],count,0)
            curr=heapq.heappop(fringe)
            if(tuple(curr[2].flatten()) in dist and curr[0]>dist[tuple(curr[2].flatten())]+heuristic_2(curr[2],goal)):continue
            count+=1
            if(np.array_equal(curr[2],goal)):return (curr[1],count,curr[0])
            else:
                for x in ['U','D','L','R']:
                 transformed=transform(x,curr[2])
                 if(not tuple(transformed.flatten()) in dist or curr[0]-heuristic_2(curr[2],goal)+1<dist[tuple(transformed.flatten())]):
                  heapq.heappush(fringe,(curr[0]+1-heuristic_2(curr[2],goal)+heuristic_2(transformed,goal),curr[1]+[x],transformed)) 
                  dist[tuple(transformed.flatten())]=curr[0]-heuristic_2(curr[2],goal)+1
    pass

# Example test case to help verify your implementation
if __name__ == "__main__":
    # Example puzzle configuration
    initial_state = np.array([
        [1, 2, 3],
        [4, 0, 5],
        [6, 7, 8]
    ])
    
    goal_state = np.array([
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 0]
    ])
    
    # Test each algorithm
    print("Testing BFS...")
    bfs_moves, bfs_expanded = bfs(initial_state, goal_state)
    print(f"BFS Solution: {bfs_moves}")
    print(f"Nodes expanded: {bfs_expanded}")
    
    print("\nTesting DFS...")
    dfs_moves, dfs_expanded = dfs(initial_state, goal_state)
    print(f"DFS Solution: {dfs_moves}")
    print(f"Nodes expanded: {dfs_expanded}")
    
    print("\nTesting Dijkstra...")
    dijkstra_moves, dijkstra_expanded, dijkstra_cost = dijkstra(initial_state, goal_state)
    print(f"Dijkstra Solution: {dijkstra_moves}")
    print(f"Nodes expanded: {dijkstra_expanded}")
    print(f"Total cost: {dijkstra_cost}")
    
    print("\nTesting A* with Displaced Tiles...")
    dt_moves, dt_expanded, dt_fscore = astar_dt(initial_state, goal_state)
    print(f"A* (DT) Solution: {dt_moves}")
    print(f"Nodes expanded: {dt_expanded}")
    print(f"Total cost: {dt_fscore}")
    
    print("\nTesting A* with Manhattan Distance...")
    md_moves, md_expanded, md_fscore = astar_md(initial_state, goal_state)
    print(f"A* (MD) Solution: {md_moves}")
    print(f"Nodes expanded: {md_expanded}")
    print(f"Total cost: {md_fscore}")