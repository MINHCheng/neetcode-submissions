class Solution {
    vector<vector<int>> dp;
    int totalSum;
    int dfs(vector<int>& nums, int target, int i, int total){
        if(i == nums.size()){
            return total == target;
        }
        if(dp[i][total+totalSum] != INT_MIN){
            return dp[i][total+totalSum];
        }
        dp[i][total + totalSum] = dfs(nums, target, i+1, total+nums[i]) + 
                                    dfs(nums, target, i+1, total-nums[i]);
        return dp[i][total + totalSum];
    }
public:
    int findTargetSumWays(vector<int>& nums, int target) {
        totalSum = accumulate(nums.begin(),nums.end(), 0);
        dp = vector<vector<int>>(nums.size(), vector<int>(2*totalSum + 1, INT_MIN));
        return dfs(nums, target, 0, 0);
        
    }

};
