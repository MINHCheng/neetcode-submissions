class Solution {
public:
    int canCompleteCircuit(vector<int>& gas, vector<int>& cost) {
        int total = accumulate(gas.begin(), gas.end(), 0) - accumulate(cost.begin(), cost.end(), 0);
        if (total < 0){
            return -1;
        }

        vector<int> dif;
        for(int i = 0; i < gas.size() ; i++){
            dif.push_back(gas[i]-cost[i]);
        }

        int res = -1;
        int tank = 0;

        for(int i = 0; i < dif.size() ; i++){
            tank += dif[i];

            if (tank < 0){
                res = -1;
                tank = 0;
            }
            else if(res == -1){
                res = i;
            }
        }
        return res;
    }
};
