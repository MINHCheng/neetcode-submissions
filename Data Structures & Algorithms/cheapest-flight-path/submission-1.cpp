class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
        //p_que total price, dst, n
        using T = std::tuple<int, int, int>;

        priority_queue<T> minHeap;
        vector<int> visit(n, INT_MAX);

        minHeap.push({0, src, 0});
        while(!minHeap.empty()){
            auto [tot, pos, stops] = minHeap.top();
            minHeap.pop();

            if(pos == dst){
                return -tot;
            }
            if(visit[pos] < stops) continue;
            visit[pos]=stops;
            if(stops > k) continue;

            for(auto& f : flights){
                if(f[0]==pos){
                    minHeap.push({tot-f[2], f[1],stops+1});
                }
            }

        }
        return -1;

    }
};
