class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        int freq[26] = {};
        for(char t : tasks) freq[t - 'A']++;

        priority_queue<int> ready;
        queue<pair<int, int>> cooldown;

        int count=0;

        for(int f : freq){
            if(f> 0) ready.push(f);
        }
        
        while(!ready.empty() || !cooldown.empty()){
            count++;
            if(!ready.empty()){
                int left = ready.top() -1;
                ready.pop();
                if(left > 0) cooldown.push({left, count + n});
            }
            if(!cooldown.empty() && cooldown.front().second == count){
                ready.push(cooldown.front().first);
                cooldown.pop();
            }
        }
        return count;
    }
};
