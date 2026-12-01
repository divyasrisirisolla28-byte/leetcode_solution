from collections import deque
from typing import List

class Solution:
    def minMoves(self, classroom: List[str], energy: int) -> int:
        m, n = len(classroom), len(classroom[0])
        litter = {}
        sx = sy = 0
        count = 0
        
        # Locate starting point 'S' and index each litter cell 'L'
        for i in range(m):
            for j in range(n):
                if classroom[i][j] == 'S':
                    sx, sy = i, j
                elif classroom[i][j] == 'L':
                    litter[(i, j)] = count
                    count += 1
                    
        # Edge case: no litter to collect
        if count == 0:
            return 0
            
        full_mask = (1 << count) - 1
        
        # best_energy[x][y][mask] records the max remaining energy seen for this state
        best_energy = [[[-1] * (1 << count) for _ in range(n)] for _ in range(m)]
        best_energy[sx][sy][0] = energy
        
        # Queue stores: (x, y, mask, current_energy, steps)
        queue = deque([(sx, sy, 0, energy, 0)])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        while queue:
            x, y, mask, e, steps = queue.popleft()
            
            # If energy is 0, the student cannot move further
            if e == 0:
                continue
                
            for dx, dy in directions:
                nx, ny = x + dx, y + dy
                
                if 0 <= nx < m and 0 <= ny < n and classroom[nx][ny] != 'X':
                    next_e = e - 1
                    next_mask = mask
                    cell = classroom[nx][ny]
                    
                    # Collect litter if present
                    if cell == 'L':
                        next_mask |= (1 << litter[(nx, ny)])
                        if next_mask == full_mask:
                            return steps + 1
                            
                    # Reset energy if on a reset area 'R'
                    elif cell == 'R':
                        next_e = energy
                        
                    # Only explore if we reach this (cell, mask) state with strictly more energy
                    if next_e > best_energy[nx][ny][next_mask]:
                        best_energy[nx][ny][next_mask] = next_e
                        queue.append((nx, ny, next_mask, next_e, steps + 1))
                        
        return -1