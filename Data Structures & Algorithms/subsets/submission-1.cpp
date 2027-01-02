class Solution {
    vector<vector<int>> cache;

    void dfs(int ind, vector<int> cur, vector<int>& nums){
        if(ind >= nums.size()) {
            cache.push_back(cur);
            return ;
        }
        dfs(ind+1, cur, nums);
        cur.push_back(nums[ind]);
        dfs(ind+1, cur, nums);
    }
public:
    vector<vector<int>> subsets(vector<int>& nums) {
        dfs(0, {}, nums);
        return cache;
    }
};
