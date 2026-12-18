class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Initialize data structures
        time_dict = dict()
        for i in range(1, n + 1):
            time_dict[i] = 1000000000 # Set max time, will be overwriting
        
        node_dict = dict()
        for node_struct in times:
            source = node_struct[0]
            if source not in node_dict:
                node_dict[source] = list()
            node_dict[source].append(node_struct)

        # Update time dict
        time_dict[k] = 0
        starting_edges = node_dict[k] if k in node_dict else []
        for node_struct in starting_edges:
            self.update_times(node_struct, 0, node_dict, time_dict)
        
        min_time = max(time_dict.values())
        if min_time == 1000000000:
            return -1
        return min_time
    
    def update_times(self, node_struct, cur_cost, node_dict, time_dict):
        source = node_struct[0]
        target = node_struct[1]
        time   = node_struct[2]

        cost_to_target = cur_cost + time

        if cost_to_target < time_dict[target]:
            time_dict[target] = cost_to_target
            target_edges = node_dict[target] if target in node_dict else []
            for target_struct in target_edges:
                self.update_times(target_struct, cost_to_target, node_dict, time_dict)
