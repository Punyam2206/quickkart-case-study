# QuickKart Tier-2 Retention: CrackNontech Case Competition

**Problem:** a 10-minute grocery app's M1 repeat rate fell from 41% to 27% across six Tier-2 cities. Was it the first-order discount cut, or the delivery experience? How should ₹18 cr be spent to reach 35% M1 for the June-2027 cohort?

**Answer (short):**
- The randomised discount test shows the cut explains only ~1.7 of the 14 points.
- Late and incomplete first orders explain ~12. A back-test reproduces January's 41% (40.4%).
- Jaipur and Lucknow lack store and rider capacity at the 5–10 PM peak, Indore lacks stock, and Chandigarh is the benchmark.
- ₹18 cr plan: 6 dark stores, 112 riders, inventory fix in 5 cities, targeted ₹50 credit on bad first orders, and a gated reserve.
- Base case: June-2027 M1 ≈ 31% (range 27–36%). 35% is a stretch goal.

## Files (`outputs/`)
| File | What it is |
|---|---|
| `PunyamSwarupPadhi_QuickKart.pdf` / `.pptx` | Submission deck (8 main + 5 appendix slides) |
| `QuickKart_Deck_Explained.pdf` | Page-by-page learning guide |
| `model.py` | City-level model + budget-constrained scenario search |
| `extras.py`, `workings.py` | Option effects, dashboard targets, `workings.xlsx` |
| `numbers.json` | Every number used in the deck |
| `build_deck.py`, `export_pdf.ps1` | Rebuild the deck (python-pptx → PowerPoint PDF export) |
| `build_guide.py` | Rebuild the learning guide (reportlab) |
| `case_study_playbook.md`, `jury_notes.md` | Method notes and Q&A prep |

## Rebuild
```
pip install numpy python-pptx openpyxl reportlab pymupdf pillow
cd outputs
python model.py && python extras.py && python workings.py && python build_deck.py
powershell -ExecutionPolicy Bypass -File export_pdf.ps1
```

The case pack itself is CrackNontech's material and is not included. See cracknontech.com.
Built with the help of an AI assistant (Claude); the analysis choices are documented in the guide.
