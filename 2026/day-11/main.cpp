
#include <iostream>
#include <fstream>
#include <sstream>
#include <string>
#include <vector>
#include <thread>
#include <algorithm>

using namespace std;
using ll = long long int;

struct Instruction {
    char op;
    ll value;
    char cond;
    ll val;
};

ll worker(
    ll start,
    ll end,
    const vector<Instruction>& ins
) {
    ll ans = 0;

    for (ll x = start; x < end; x++) {
        ll acc = x;

        for (const auto& inst : ins) {
            if (inst.cond == '<' && acc >= inst.val) continue;
            if (inst.cond == '>' && acc <= inst.val) continue;

            if (inst.op == '+') {
                acc += inst.value;
            } else {
                acc = inst.value - acc;
            }
        }

        ans += (acc == 2026);
    }

    return ans;
}

ll part2(const string& inp) {
    vector<Instruction> ins;
    stringstream ss(inp);
    string line;

    while (getline(ss, line)) {
        int if_pos = line.find(" if ");
        string operation = line.substr(0, if_pos);

        char cond = '\0';
        ll val = 0;

        if (if_pos != string::npos) {
            string condition = line.substr(if_pos + 4);
            stringstream cs(condition);
            string acc, op;
            cs >> acc >> op >> val;
            cond = op[0];
        }

        int eq_pos = operation.find(" = ");
        string expr = operation.substr(eq_pos + 3);

        char op;
        ll value;

        int plus_pos = expr.find(" + ");
        int minus_pos = expr.find(" - ");

        if (plus_pos != string::npos) {
            op = '+';
            value = stoll(expr.substr(plus_pos + 3));
        } else {
            op = '-';
            value = stoll(expr.substr(0, minus_pos));
        }

        ins.push_back({op, value, cond, val});
    }

    const ll start = -100000000000LL;
    const ll end = 100000000000LL;

    int workers = thread::hardware_concurrency();
    if (workers == 0) workers = 4;

    ll chunk = (end - start + workers - 1) / workers;

    vector<thread> threads;
    vector<ll> results(workers, 0);

    for (int i = 0; i < workers; i++) {
        ll lo = start + i * chunk;
        ll hi = min(lo + chunk, end);

        if (lo >= end) break;

        threads.emplace_back([&, i, lo, hi]() {
            results[i] = worker(lo, hi, ins);
        });
    }

    for (auto& t : threads) {
        t.join();
    }

    ll ans = 0;

    for (auto result : results) {
        ans += result;
    }

    return ans;
}

int main() {
    ifstream file("in.txt");
    stringstream arr;
    arr << file.rdbuf();
    string inp = arr.str();

    cout << part2(inp) << '\n';

    return 0;
}
