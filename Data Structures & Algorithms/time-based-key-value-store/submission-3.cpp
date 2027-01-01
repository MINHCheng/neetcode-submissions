class TimeMap {
    unordered_map<string, vector<pair<string, int>>> cache;
public:
    TimeMap() {}
    
    void set(string key, string value, int timestamp) {
        this->cache[key].push_back({value, timestamp});
    }
    
    string get(string key, int timestamp) {
        if(!cache.contains(key)) return "";
        auto& values = this->cache[key];
        int l=0,r=(int)values.size()-1;
        string result = "";
        while(l <= r){
            int m =l+(r-l)/2;
            if(values[m].second <= timestamp){
                result = values[m].first;
                l = m + 1;
            }
            else r = m-1;
        }
        return result;
    }
};
