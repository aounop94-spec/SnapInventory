# SnapInventory

Turn a photograph into a checked inventory list you can download. In this three-hour introductory lab for BS Artificial Intelligence at SEECS, NUST, you wire a pretrained object detector into a Python web app, test your code, and deploy it online.

**[Open the lab handout (`LAB.md`) →](LAB.md)**

Everything runs in your browser with GitHub Codespaces and deploys to Streamlit Community Cloud—no local setup, webcam, API key, or paid plan is required. The pretrained model and sample photos are included.

![SnapInventory detecting office equipment such as chairs, monitors, a keyboard, books, and a potted plant in the main sample photo.](docs/completed-example.png)

---

## Project submission

*Students: complete this section after deploying your app (see Section 7 of `LAB.md`). Answer the three questions in your own words (1–2 lines each) without using AI tools.*

- **Live app:** *(paste your `https://...streamlit.app` link here)*

### Confidence threshold experiment

1. **Using the `Office equipment` sample photo, choose two confidence settings that produce different inventory results. What settings did you choose, and how did the detected objects and their counts change?**
   *Write your 1–2 line answer here.*
I tested the Office equipment photo at 0.35 and 0.70 confidence. At 0.35, the app detected more items (like chairs, books, a tv, a keyboard, and a potted plant), whereas raising it to 0.70 filtered out the less certain guesses and lowered the total object count.
2. **Which function you implemented controls this behaviour, and how does it decide which detections to keep?**
   *Write your 1–2 line answer here.*
   The filter_predictions(predictions, threshold) function in inventory.py controls this behavior. It checks each detected object's "confidence" score and only keeps the items whose score is greater than or equal to the slider's threshold.

3. **In a real warehouse, store, or lab inventory system, what practical problem could happen if this threshold were set too low or too high?**
   *Write your 1–2 line answer here.*
   	If the threshold is set too low, the system will count false objects that aren't actually there (phantom inventory). If it is set too high, it will miss real items in the photo and undercount the stock.

   URL:https://snapinventory-awxtcbjknqn5a3okd3vqh6.streamlit.app/