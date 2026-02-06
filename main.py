from dataset import load_csv
from reconstruct_prg import reconstruct_programs
from utils import normalize_legible, verdict
from rkr_gst import rkrgst_segments

CSV_FILE = "climbing_stairs.csv"

# =====================================================
# PIPELINE
# =====================================================
df = load_csv(CSV_FILE)
programs, languages = reconstruct_programs(df)
tokenized_programs = [normalize_legible(p) for p in programs]

print(f"[+] Programs reconstructed: {len(programs)}")

# =====================================================
# REFERENCE-BASED PLAGIARISM ANALYSIS (IMPORTANT)
# =====================================================
REFERENCE_INDEX = 3

ref_tokens = tokenized_programs[REFERENCE_INDEX]
ref_lang = languages[REFERENCE_INDEX]

print(f"\n[+] Using Program {REFERENCE_INDEX} as REFERENCE")
print(f"[+] Reference Language: {ref_lang}\n")

for i in range(len(tokenized_programs)):

    if i == REFERENCE_INDEX:
        continue

    t2 = tokenized_programs[i]
    segs = rkrgst_segments(ref_tokens, t2)

    if not segs:
        print(f"[i] Compared {REFERENCE_INDEX} vs {i} → No matching segments")
        continue

    matched = sum(k for _, _, k in segs)
    similarity = (2 * matched) / (len(ref_tokens) + len(t2))

    print("\n" + "=" * 72)
    print("DETAILED PLAGIARISM ANALYSIS (RKRGST)")
    print("=" * 72)
    print(f"Reference Program Index : {REFERENCE_INDEX}")
    print(f"Compared Program Index  : {i}")
    print(f"Reference Language      : {ref_lang}")
    print(f"Compared Language       : {languages[i]}")
    print("-" * 72)
    print(f"Tokens (Reference)      : {len(ref_tokens)}")
    print(f"Tokens (Compared)       : {len(t2)}")
    print(f"Matching Tiles          : {len(segs)}")
    print(f"Matched Tokens          : {matched}")
    print(f"Similarity Score        : {similarity * 100:.2f}%")
    print(f"VERDICT                 : {verdict(similarity)}")
    print("=" * 72)
