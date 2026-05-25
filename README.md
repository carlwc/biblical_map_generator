# Biblical Map Generator v3.2

**Professional-quality geographical maps for biblical history teaching**

Create clean, accurate maps of the biblical world for sermons, Bible studies, and PowerPoint presentations. No more cluttered Google Maps screenshots!

---

## What This Does

This application generates **real geographical maps** showing:
- Accurate coastlines, rivers, and borders
- Biblical-era cities with precise locations
- Customizable highlighting for your lessons
- High-quality exports (300 DPI) for PowerPoint and printing
- No modern clutter - just the biblical world

**Perfect for:** Pastors, Bible teachers, Sunday school, seminary students, ministry presentations

---

## Quick Start (Never Used This Before?)

### Step 1: Install Python
1. Go to [python.org/downloads](https://python.org/downloads)
2. Download Python 3.8 or higher
3. **IMPORTANT:** During installation, check the box "Add Python to PATH"
4. Complete installation

### Step 2: Install Required Libraries
Open **Command Prompt** (Windows) or **Terminal** (Mac/Linux) and type:

```bash
pip install matplotlib numpy cartopy
```
or better yet:

```bash
pip -r requirements.txt
```

This takes 5-10 minutes (Cartopy is large but essential for real maps)

**If Cartopy fails:**
- Windows: Try `conda install -c conda-forge cartopy`
- Mac/Linux: You may need to install build tools first

### Step 3: Run the Application
1. Download and extract this ZIP file
2. Open Command Prompt/Terminal
3. Navigate to the folder containing `biblical_map_generator.py`
4. Type: `python biblical_map_generator.py`
5. Press Enter

**A window opens - you're ready!**

---

## First Map in 60 Seconds

Let's create a map showing Jesus' life:

1. **Region:** Leave it as "israel_palestine" (already selected)
2. **Title:** Type "Jesus' Early Life"
3. **Cities:** In the list, hold Ctrl and click:
   - Bethlehem
   - Nazareth
   - Capernaum
   - Jerusalem
4. **Generate:** Click the "Generate Map" button
5. **Save:** Click "Save PNG" and save to your Desktop

**Done!** You now have a professional map ready for PowerPoint.

---

## Available Regions

The app includes **9 biblical regions**:

| Region | Use For | Key Cities |
|--------|---------|------------|
| **Israel & Palestine** | Life of Jesus, prophets | Jerusalem, Bethlehem, Nazareth, Capernaum |
| **Asia Minor** | Seven Churches, Paul's journeys | Ephesus, Smyrna, Antioch, Tarsus |
| **Greece** | Paul's Greek ministry | Athens, Corinth, Thessalonica, Philippi |
| **Europe - Paul's Journeys** | Book of Acts, Paul's travels | Rome, Athens, Corinth, Ephesus, Malta |
| **Asia Minor + Israel** | Connections between regions | Antioch, Damascus, Jerusalem |
| **Mesopotamia** | Abraham, Exile, Daniel | Babylon, Ur, Nineveh, Haran |
| **Egypt** | Exodus, Joseph | Memphis, Goshen, Alexandria |
| **Roman Empire** | Christianity spreading | Rome, Carthage, Athens, Jerusalem |
| **Mediterranean** | Overview of biblical world | All major cities around Mediterranean |

---

## Key Features

### 1. Real Geography
Unlike simple coordinate plots, this uses **actual geographical data**:
- Coastlines from real map databases
- Rivers (Nile, Jordan, Euphrates, Tigris)
- Seas (Mediterranean, Dead Sea, Red Sea, etc.)
- Modern political borders shown as dotted lines

### 2. Flexible City Display

**Three modes:**

**A) Blank Map** (just geography, no cities)
- Uncheck "Show all cities"
- Don't select any cities
- Perfect for intro slides

**B) Only Highlighted Cities** (your lesson focus)
- Uncheck "Show all cities"  
- Select specific cities
- Clean, focused maps

**C) All Cities with Highlights** (context + focus)
- Check "Show all cities"
- Select cities to highlight (appear RED)
- Others appear GRAY for context

### 3. Custom Markers
Add your own locations with **blue star markers**:
- Battles (e.g., "Battle of Jericho")
- Events (e.g., "Red Sea Crossing")
- Mountains (e.g., "Mount Sinai")

**How to find coordinates:**
1. Right-click location in Google Maps
2. Click the coordinates shown
3. First number = Latitude, Second = Longitude
4. Enter into app and click "Add Marker"

### 4. High-Quality Export
- **PNG:** 300 DPI - perfect for PowerPoint (recommended)
- **PDF:** 300 DPI - ideal for printing handouts

Maps stay sharp even when enlarged on large screens!

---

## Documentation

### For Complete Beginners
**Read USER_GUIDE.txt** - Comprehensive guide covering:
- Understanding the interface
- Creating your first map (step-by-step)
- All regions explained
- Advanced features
- Teaching tips
- Troubleshooting
- 8 detailed examples

### For Quick Reference
**INSTALL.txt** - Installation help and troubleshooting

---

## Common Use Cases

### Example 1: Life of Jesus
```
Region: israel_palestine
Cities: Bethlehem, Nazareth, Capernaum, Jerusalem
Title: "Key Locations in Jesus' Life"
Result: Overview map for gospel teaching
```

### Example 2: Paul in Thessalonica
```
Region: greece
Cities: Thessalonica (only)
Show all cities: UNCHECKED
Title: "Paul's Ministry in Thessalonica"
Result: Clean focus for 1 & 2 Thessalonians
```

### Example 3: Paul's Second Journey
```
Region: europe_pauls_journey
Cities: Philippi, Thessalonica, Athens, Corinth
Title: "Paul's Second Missionary Journey"
Result: Route across Greece clearly visible
```

### Example 4: The Exodus
```
Region: egypt
Cities: Goshen
Custom markers: "Red Sea Crossing", "Mount Sinai"
Title: "The Exodus from Egypt"
Result: Journey from Egypt to Sinai
```

### Example 5: Seven Churches
```
Region: asia_minor
Cities: Ephesus, Smyrna, Pergamum, Thyatira, 
        Sardis, Philadelphia, Laodicea
Show all cities: UNCHECKED
Title: "The Seven Churches of Revelation"
Result: Only the 7 churches shown
```

---

## Teaching Tips

### 1. Progressive Revelation
Don't show everything at once. Create a series:
- Slide 1: Blank map (geography only)
- Slide 2: Add starting city
- Slide 3: Add destination
- Slide 4: Show full journey

Keeps your audience engaged!

### 2. Limit Highlighted Cities
Maximum 5-7 cities per map for clarity.

Too many? Create multiple maps:
- "Paul's First Journey" (4 cities)
- "Paul's Second Journey" (5 cities)
- "Paul's Third Journey" (6 cities)

### 3. Use Descriptive Titles
**Bad:** "Map 1"  
**Good:** "Paul's Journey from Antioch to Jerusalem"

**Bad:** "Israel"  
**Good:** "Jesus' Ministry in Galilee"

### 4. Combine with Other Visuals
Effective presentation sequence:
1. **Map slide** - Where we're talking about
2. **Photo slide** - What it looks like today
3. **Teaching slide** - What happened there
4. **Application slide** - What it means for us

---

## Troubleshooting

### "No module named 'cartopy'"
**Problem:** Cartopy didn't install  
**Solution:** 
```bash
pip install cartopy
# OR
conda install -c conda-forge cartopy
```
Note: App works without Cartopy but maps won't be as detailed

### Cities still show when unchecked
**Problem:** Cities selected in list  
**Solution:** Click elsewhere to deselect all cities before generating

### Can't select multiple cities
**Problem:** Not holding Ctrl/Cmd  
**Solution:** Hold Ctrl (Windows) or Cmd (Mac) while clicking cities

### Custom marker doesn't appear
**Problem:** Coordinates wrong or outside region  
**Solution:** 
- Double-check longitude/latitude order
- Verify coordinates fall within region bounds
- Example for Israel: Lon 34-36, Lat 29-33

### Text too small in PowerPoint
**Problem:** Image inserted too small  
**Solution:** Enlarge the image in PowerPoint - it's 300 DPI and stays sharp

---

## Frequently Asked Questions

**Q: Can I use these maps in my church presentations?**  
A: Yes! Maps you create are yours to use freely for teaching, presentations, handouts, etc.

**Q: Do I need internet to use this?**  
A: After installation, Cartopy may download map data once. After that, works offline.

**Q: Can I add my own cities?**  
A: Use custom markers (blue stars) - easier than editing code and works perfectly.

**Q: How do I update to newer versions?**  
A: Download new version and run it. Your saved PNG/PDF files are unaffected.

**Q: Will this work on Mac/Linux?**  
A: Yes! Python runs on all platforms. Installation is similar.

**Q: Can I change the colors?**  
A: Highlighted cities are RED, others GRAY, custom markers BLUE. This ensures consistency and clarity.

**Q: How accurate are the city locations?**  
A: All coordinates are based on scholarly archaeological and historical data.

**Q: Can I print these maps?**  
A: Yes! Export as PDF for best print quality (300 DPI).

---

## System Requirements

- **Operating System:** Windows 7+, macOS 10.12+, or Linux
- **Python:** 3.8 or higher
- **RAM:** 4GB recommended
- **Disk Space:** 500MB for libraries
- **Display:** Any resolution (optimized for 1920x1080)

---

## What's New in v3.2

### New Regions
- **Europe (Paul's Journeys)** - Rome, Athens, Corinth, Thessalonica, Malta  
- **Greece** - Focused view for teaching Greek epistles  
- **Asia Minor + Israel** - Both regions in one view  
- **Roman Empire** - Full Mediterranean scope

### New Features
- Blank map option (uncheck "Show all cities")  
- Selective city display (show only what you highlight)  
- Custom markers with blue stars  
- Fixed checkbox bug (v3.1)

### More Cities
Added 30+ cities including:
- Philippi, Berea (Greece)
- Malta, Cyprus (islands)
- Bethsaida, Cana, Emmaus (Israel)
- Troas, Miletus, Attalia (Asia Minor)

---

## Support

### Need Help?
1. **Read USER_GUIDE.txt** - Comprehensive beginner guide
2. **Check INSTALL.txt** - Installation troubleshooting
3. **Try the examples** - USER_GUIDE.txt has 8 detailed examples

### Found a Bug?
Note the error message and what you were doing when it occurred.

---

## For Your Ministry

This tool was created to serve Bible teachers and pastors who need quality maps for teaching God's Word. 

**May your teaching be blessed!**

> *"Go into all the world and preach the gospel to all creation."* - Mark 16:15

---

## License

Free for educational and ministry use. Maps you create are yours to use in:
- Church presentations
- Bible studies
- Sunday school materials
- Seminary papers
- Ministry handouts
- Personal study

---

## File Structure

```
biblical_map_generator_v3.2/
├── biblical_map_generator.py  (Main application)
├── requirements.txt            (Python libraries needed)
├── README.md                   (This file)
├── USER_GUIDE.txt             (Complete beginner guide)
└── INSTALL.txt                (Installation help)
```

---

## Getting Started Checklist

- [ ] Python 3.8+ installed
- [ ] Ran `pip install matplotlib numpy cartopy`
- [ ] Application runs (`python biblical_map_generator.py`)
- [ ] Created first test map
- [ ] Read USER_GUIDE.txt sections relevant to your needs
- [ ] Saved maps to organized folder
- [ ] Ready to teach!

---

**Version:** 3.2  
**Last Updated:** May 2026  
**Requires:** Python 3.8+, matplotlib, numpy, cartopy

---

*Built for Bible teachers, by someone who understands your needs.*
