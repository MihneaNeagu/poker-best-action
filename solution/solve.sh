#!/bin/bash
python3 - << PYEOF
content = open("/app/poker_advisor.py").read()
content = content.replace("bet_to_call / (pot_size + pot_size)", "bet_to_call / (pot_size + bet_to_call)")
open("/app/poker_advisor.py","w").write(content)
PYEOF
python /app/poker_advisor.py
