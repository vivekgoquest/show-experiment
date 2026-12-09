# Components of the production page

The page's structure is locked (see AGENTS.md). Change only what is listed here: replace a picture file with a new one
of the same name and format, or edit a text field in `docs/data.json`. Never add, remove or rename a character, scene,
frame, place, prop or picture. `python3 tools/page_lock.py check` must pass before you push.

## Casting: 16 characters (fixed)

| Character | Face picture | Text fields in `data.json` → `cast` |
|---|---|---|
| Madhavi | `docs/img/face-madhavi.jpg` | who, wants, manner, wardrobe, facts, card |
| Vinay | `docs/img/face-vinay.jpg` | who, wants, manner, wardrobe, facts, card |
| Savitri | `docs/img/face-savitri.jpg` | who, wants, manner, wardrobe, facts, card |
| Reena | `docs/img/face-reena.jpg` | who, wants, manner, wardrobe, facts, card |
| Nikhil | `docs/img/face-nikhil.jpg` | who, wants, manner, wardrobe, facts, card |
| Kabir | `docs/img/face-kabir.jpg` | who, wants, manner, wardrobe, facts, card |
| Meethi | `docs/img/face-meethi.jpg` | who, wants, manner, wardrobe, facts, card |
| Maansi | `docs/img/face-maansi.jpg` | who, wants, manner, wardrobe, facts, card |
| Vimla | `docs/img/face-vimla.jpg` | who, wants, manner, wardrobe, facts, card |
| Gopal | `docs/img/face-gopal.jpg` | who, wants, manner, wardrobe, facts, card |
| Avinash | `docs/img/face-avinash.jpg` | who, wants, manner, wardrobe, facts, card |
| Rashmi | `docs/img/face-rashmi.jpg` | who, wants, manner, wardrobe, facts, card |
| Varsha Ki Maa | `docs/img/face-varsha-ki-maa.jpg` | who, wants, manner, wardrobe, facts, card |
| Varsha Ke Papa | `docs/img/face-varsha-ke-papa.jpg` | who, wants, manner, wardrobe, facts, card |
| Tauji | `docs/img/face-tauji.jpg` | who, wants, manner, wardrobe, facts, card |
| Taiji | `docs/img/face-taiji.jpg` | who, wants, manner, wardrobe, facts, card |

## Places

| Place | Picture | Text |
|---|---|---|
| Saxena dining room | `docs/img/place-saxena-dining_a.jpg` | scenes |
| Saxena dining room, towards the courtyard | `docs/img/place-saxena-dining_b.jpg` | scenes |
| Parents' dining room, Chowk | `docs/img/place-chowk-dining_a.jpg` | scenes |
| Parents' dining room, window side | `docs/img/place-chowk-dining_b.jpg` | scenes |
| Madhavi's room: mirror and door | `docs/img/place-madhavi-room_a.jpg` | scenes |
| Madhavi's room, wide | `docs/img/place-madhavi-room_b.jpg` | scenes |
| Saxena sitting room | `docs/img/place-sitting-room_a.jpg` | scenes |
| Sitting room, towards the street door | `docs/img/place-sitting-room_b.jpg` | scenes |
| The lane near Aminabad | `docs/img/place-lane.jpg` | scenes |
| Parents' house from the lane, Chowk | `docs/img/place-chowk-exterior.jpg` | scenes |
| Saxena courtyard | `docs/img/place-courtyard.jpg` | scenes |

## Props

| Prop | Picture | Text |
|---|---|---|
| Roti tin | `docs/img/prop-roti-tin.jpg` | use |
| Nafees Tailors chair | `docs/img/prop-nafees-chair.jpg` | use |
| Fish in the ladle | `docs/img/prop-fish-ladle.jpg` | use |
| Madhavi's spectacles and bindi packet | `docs/img/prop-spectacles-bindi.jpg` | use |
| Vinay's tray: milk, poha, banana | `docs/img/prop-milk-tray.jpg` | use |
| Khasta kachoris | `docs/img/prop-kachori-platter.jpg` | use |
| Savitri's separate dal and the damp cloth | `docs/img/prop-savitri-dal-cloth.jpg` | use |
| "Press the bell hard." | `docs/img/prop-bell-note.jpg` | use |

## Scenes: 9 (fixed)

Text fields: `scenes[].intent`, `logic`, `aes`; `scene_blocks[<title>]` (the auteur script's blocks).
Per-scene pictures (costume looks, places, props) are listed in `scene_assets[<title>]`.

## Storyboard: 169 frames (fixed numbers)

Each frame `n` has one picture at `docs/img/<file>` (below) and text fields `shot`, `dial` (dialogue), `auteur` (the script line).
To publish a new drawing of frame n, overwrite its picture file, keeping the name and the JPG format.

| Frame | Scene | CAM | Picture |
|---|---|---|---|
| 1 | Scene 1. EXT. RESIDENTIAL LANE NEAR AMIN | 01 | `docs/img/sb-001.jpg` |
| 2 | Scene 1. EXT. RESIDENTIAL LANE NEAR AMIN | 02 | `docs/img/sb-002.jpg` |
| 3 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 03 | `docs/img/sb-003.jpg` |
| 4 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 04 | `docs/img/sb-004.jpg` |
| 5 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 04 | `docs/img/sb-005.jpg` |
| 6 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 05 | `docs/img/sb-006.jpg` |
| 7 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 06 | `docs/img/sb-007.jpg` |
| 8 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 06 | `docs/img/sb-008.jpg` |
| 9 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 06 | `docs/img/sb-009.jpg` |
| 10 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 07 | `docs/img/sb-010.jpg` |
| 11 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 07 | `docs/img/sb-011.jpg` |
| 12 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 08 | `docs/img/sb-012.jpg` |
| 13 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 08 | `docs/img/sb-013.jpg` |
| 14 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 08 | `docs/img/sb-014.jpg` |
| 15 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 09 | `docs/img/sb-015.jpg` |
| 16 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 09 | `docs/img/sb-016.jpg` |
| 17 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 09 | `docs/img/sb-017.jpg` |
| 18 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 10 | `docs/img/sb-018.jpg` |
| 19 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 10 | `docs/img/sb-019.jpg` |
| 20 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 11 | `docs/img/sb-020.jpg` |
| 21 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 11 | `docs/img/sb-021.jpg` |
| 22 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 12 | `docs/img/sb-022.jpg` |
| 23 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 12 | `docs/img/sb-023.jpg` |
| 24 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 12 | `docs/img/sb-024.jpg` |
| 25 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 12 | `docs/img/sb-025.jpg` |
| 26 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 13 | `docs/img/sb-026.jpg` |
| 27 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 13 | `docs/img/sb-027.jpg` |
| 28 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 13 | `docs/img/sb-028.jpg` |
| 29 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 14 | `docs/img/sb-029.jpg` |
| 30 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 14 | `docs/img/sb-030.jpg` |
| 31 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 15 | `docs/img/sb-031.jpg` |
| 32 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 15 | `docs/img/sb-032.jpg` |
| 33 | Scene 2. INT. SAXENA HOUSE – DINING ROOM | 15 | `docs/img/sb-033.jpg` |
| 34 | Scene 3. EXT. MADHAVI’S PARENTS’ HOUSE – | 16 | `docs/img/sb-034.jpg` |
| 35 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 17 | `docs/img/sb-035.jpg` |
| 36 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 17 | `docs/img/sb-036.jpg` |
| 37 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 18 | `docs/img/sb-037.jpg` |
| 38 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 18 | `docs/img/sb-038.jpg` |
| 39 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 19 | `docs/img/sb-039.jpg` |
| 40 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 19 | `docs/img/sb-040.jpg` |
| 41 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 20 | `docs/img/sb-041.jpg` |
| 42 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 20 | `docs/img/sb-042.jpg` |
| 43 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 21 | `docs/img/sb-043.jpg` |
| 44 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 21 | `docs/img/sb-044.jpg` |
| 45 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 21 | `docs/img/sb-045.jpg` |
| 46 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 22 | `docs/img/sb-046.jpg` |
| 47 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 22 | `docs/img/sb-047.jpg` |
| 48 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 22 | `docs/img/sb-048.jpg` |
| 49 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 22 | `docs/img/sb-049.jpg` |
| 50 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 23 | `docs/img/sb-050.jpg` |
| 51 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 23 | `docs/img/sb-051.jpg` |
| 52 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 23 | `docs/img/sb-052.jpg` |
| 53 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 24 | `docs/img/sb-053.jpg` |
| 54 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 24 | `docs/img/sb-054.jpg` |
| 55 | Scene 4. INT. MADHAVI’S PARENTS’ HOUSE – | 25 | `docs/img/sb-055.jpg` |
| 56 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 26 | `docs/img/sb-056.jpg` |
| 57 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 26 | `docs/img/sb-057.jpg` |
| 58 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 26 | `docs/img/sb-058.jpg` |
| 59 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 27 | `docs/img/sb-059.jpg` |
| 60 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 27 | `docs/img/sb-060.jpg` |
| 61 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 27 | `docs/img/sb-061.jpg` |
| 62 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 28 | `docs/img/sb-062.jpg` |
| 63 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 28 | `docs/img/sb-063.jpg` |
| 64 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 28 | `docs/img/sb-064.jpg` |
| 65 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 29 | `docs/img/sb-065.jpg` |
| 66 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 29 | `docs/img/sb-066.jpg` |
| 67 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 30 | `docs/img/sb-067.jpg` |
| 68 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 30 | `docs/img/sb-068.jpg` |
| 69 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 31 | `docs/img/sb-069.jpg` |
| 70 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 31 | `docs/img/sb-070.jpg` |
| 71 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 31 | `docs/img/sb-071.jpg` |
| 72 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 32 | `docs/img/sb-072.jpg` |
| 73 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 32 | `docs/img/sb-073.jpg` |
| 74 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 33 | `docs/img/sb-074.jpg` |
| 75 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 33 | `docs/img/sb-075.jpg` |
| 76 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 33 | `docs/img/sb-076.jpg` |
| 77 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 34 | `docs/img/sb-077.jpg` |
| 78 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 34 | `docs/img/sb-078.jpg` |
| 79 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 35 | `docs/img/sb-079.jpg` |
| 80 | Scene 5. INT. SAXENA HOUSE – DINING ROOM | 35 | `docs/img/sb-080.jpg` |
| 81 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 35 | `docs/img/sb-081.jpg` |
| 82 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 35 | `docs/img/sb-082.jpg` |
| 83 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 36 | `docs/img/sb-083.jpg` |
| 84 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 36 | `docs/img/sb-084.jpg` |
| 85 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 36 | `docs/img/sb-085.jpg` |
| 86 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 37 | `docs/img/sb-086.jpg` |
| 87 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 38 | `docs/img/sb-087.jpg` |
| 88 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 38 | `docs/img/sb-088.jpg` |
| 89 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 39 | `docs/img/sb-089.jpg` |
| 90 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 39 | `docs/img/sb-090.jpg` |
| 91 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 40 | `docs/img/sb-091.jpg` |
| 92 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 40 | `docs/img/sb-092.jpg` |
| 93 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 41 | `docs/img/sb-093.jpg` |
| 94 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 41 | `docs/img/sb-094.jpg` |
| 95 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 37 | `docs/img/sb-095.jpg` |
| 96 | Scene 5 (CONTINUED). INT. SAXENA HOUSE – | 42 | `docs/img/sb-096.jpg` |
| 97 | Scene 6. EXT. SAXENA HOUSE – COURTYARD – | 43 | `docs/img/sb-097.jpg` |
| 98 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 44 | `docs/img/sb-098.jpg` |
| 99 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 44 | `docs/img/sb-099.jpg` |
| 100 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 45 | `docs/img/sb-100.jpg` |
| 101 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 45 | `docs/img/sb-101.jpg` |
| 102 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 46 | `docs/img/sb-102.jpg` |
| 103 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 46 | `docs/img/sb-103.jpg` |
| 104 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 47 | `docs/img/sb-104.jpg` |
| 105 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 47 | `docs/img/sb-105.jpg` |
| 106 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 48 | `docs/img/sb-106.jpg` |
| 107 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 48 | `docs/img/sb-107.jpg` |
| 108 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 49 | `docs/img/sb-108.jpg` |
| 109 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 49 | `docs/img/sb-109.jpg` |
| 110 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 50 | `docs/img/sb-110.jpg` |
| 111 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 50 | `docs/img/sb-111.jpg` |
| 112 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 50 | `docs/img/sb-112.jpg` |
| 113 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 51 | `docs/img/sb-113.jpg` |
| 114 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 51 | `docs/img/sb-114.jpg` |
| 115 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 52 | `docs/img/sb-115.jpg` |
| 116 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 52 | `docs/img/sb-116.jpg` |
| 117 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 53 | `docs/img/sb-117.jpg` |
| 118 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 53 | `docs/img/sb-118.jpg` |
| 119 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 54 | `docs/img/sb-119.jpg` |
| 120 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 54 | `docs/img/sb-120.jpg` |
| 121 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 55 | `docs/img/sb-121.jpg` |
| 122 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 55 | `docs/img/sb-122.jpg` |
| 123 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 56 | `docs/img/sb-123.jpg` |
| 124 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 56 | `docs/img/sb-124.jpg` |
| 125 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 56 | `docs/img/sb-125.jpg` |
| 126 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 57 | `docs/img/sb-126.jpg` |
| 127 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 57 | `docs/img/sb-127.jpg` |
| 128 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 57 | `docs/img/sb-128.jpg` |
| 129 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 58 | `docs/img/sb-129.jpg` |
| 130 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 58 | `docs/img/sb-130.jpg` |
| 131 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 58 | `docs/img/sb-131.jpg` |
| 132 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 59 | `docs/img/sb-132.jpg` |
| 133 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 59 | `docs/img/sb-133.jpg` |
| 134 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 60 | `docs/img/sb-134.jpg` |
| 135 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 60 | `docs/img/sb-135.jpg` |
| 136 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 60 | `docs/img/sb-136.jpg` |
| 137 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 61 | `docs/img/sb-137.jpg` |
| 138 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 61 | `docs/img/sb-138.jpg` |
| 139 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 61 | `docs/img/sb-139.jpg` |
| 140 | Scene 7. INT. SAXENA HOUSE – MADHAVI’S R | 62 | `docs/img/sb-140.jpg` |
| 141 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 63 | `docs/img/sb-141.jpg` |
| 142 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 63 | `docs/img/sb-142.jpg` |
| 143 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 64 | `docs/img/sb-143.jpg` |
| 144 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 64 | `docs/img/sb-144.jpg` |
| 145 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 65 | `docs/img/sb-145.jpg` |
| 146 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 65 | `docs/img/sb-146.jpg` |
| 147 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 66 | `docs/img/sb-147.jpg` |
| 148 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 66 | `docs/img/sb-148.jpg` |
| 149 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 67 | `docs/img/sb-149.jpg` |
| 150 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 67 | `docs/img/sb-150.jpg` |
| 151 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 68 | `docs/img/sb-151.jpg` |
| 152 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 68 | `docs/img/sb-152.jpg` |
| 153 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 69 | `docs/img/sb-153.jpg` |
| 154 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 69 | `docs/img/sb-154.jpg` |
| 155 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 70 | `docs/img/sb-155.jpg` |
| 156 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 70 | `docs/img/sb-156.jpg` |
| 157 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 71 | `docs/img/sb-157.jpg` |
| 158 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 71 | `docs/img/sb-158.jpg` |
| 159 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 71 | `docs/img/sb-159.jpg` |
| 160 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 71 | `docs/img/sb-160.jpg` |
| 161 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 72 | `docs/img/sb-161.jpg` |
| 162 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 72 | `docs/img/sb-162.jpg` |
| 163 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 73 | `docs/img/sb-163.jpg` |
| 164 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 73 | `docs/img/sb-164.jpg` |
| 165 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 73 | `docs/img/sb-165.jpg` |
| 166 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 74 | `docs/img/sb-166.jpg` |
| 167 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 74 | `docs/img/sb-167.jpg` |
| 168 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 75 | `docs/img/sb-168.jpg` |
| 169 | Scene 8. INT. SAXENA HOUSE – SITTING ROO | 75 | `docs/img/sb-169.jpg` |
