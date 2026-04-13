#!/bin/bash
# Generates all 9 library concepts via the /api/generate endpoint
# and saves each result to media/library/<id>.json
set -e

PORT="${PORT:-4444}"
API_BASE="http://localhost:${PORT}"

LIBRARY_DIR="/home/user/workspace/mathviz/media/library"
mkdir -p "$LIBRARY_DIR"

declare -A PROMPTS
PROMPTS["pythagorean_theorem"]="Explain the Pythagorean theorem step by step, showing visually why a squared plus b squared equals c squared using squares drawn on each side of a right triangle"
PROMPTS["trig_unit_circle"]="Explain the unit circle and trigonometry, showing how sine and cosine are defined as coordinates on a unit circle as the angle rotates"
PROMPTS["derivative"]="Explain the derivative as the slope of a tangent line, showing how the secant line approaches the tangent as the interval shrinks"
PROMPTS["limit"]="Explain the concept of a limit in calculus, showing how a function approaches a value from both sides"
PROMPTS["integration"]="Explain integration and the area under a curve, showing Riemann rectangles converging to the exact integral"
PROMPTS["quadratic_formula"]="Explain the quadratic formula and how it finds the roots of a parabola, showing the derivation by completing the square"
PROMPTS["vectors"]="Explain vectors and linear combination, visualizing vector addition using the parallelogram rule"
PROMPTS["exponential_growth"]="Explain exponential growth versus linear growth, showing how they compare over time"
PROMPTS["binomial_distribution"]="Explain the binomial distribution and probability, animating the bar chart as n increases"

ORDER=(
  "pythagorean_theorem"
  "trig_unit_circle"
  "derivative"
  "limit"
  "integration"
  "quadratic_formula"
  "vectors"
  "exponential_growth"
  "binomial_distribution"
)

for id in "${ORDER[@]}"; do
  prompt="${PROMPTS[$id]}"
  echo ""
  echo "=== Generating: $id ==="
  echo "    Prompt: $prompt"
  
  OUTFILE="$LIBRARY_DIR/${id}.json"
  
  # Skip if already done
  if [ -f "$OUTFILE" ]; then
    echo "    Already exists, skipping."
    continue
  fi
  
  RESPONSE=$(curl -s --max-time 600 -X POST "${API_BASE}/api/generate" \
    -H "Content-Type: application/json" \
    -d "{\"prompt\": \"$prompt\"}" 2>&1)
  
  # Check for error
  if echo "$RESPONSE" | python3 -c "import sys,json; d=json.load(sys.stdin); exit(0 if 'videoData' in d else 1)" 2>/dev/null; then
    # Save just what we need (videoData + subtitleCues + hasVoiceover)
    echo "$RESPONSE" | python3 -c "
import sys, json
d = json.load(sys.stdin)
out = {
  'id': '$id',
  'prompt': '$prompt',
  'videoData': d.get('videoData',''),
  'subtitleCues': d.get('subtitleCues',[]),
  'hasVoiceover': d.get('hasVoiceover', False),
  'className': d.get('className',''),
}
print(json.dumps(out))
" > "$OUTFILE"
    SIZE=$(du -sh "$OUTFILE" | cut -f1)
    echo "    ✓ Saved ($SIZE)"
  else
    echo "    ✗ FAILED"
    echo "$RESPONSE" | head -c 500
  fi
done

echo ""
echo "=== Done ==="
ls -lh "$LIBRARY_DIR/"
