"""Report text for module_summary (shared by the Word and PDF renderers).

Every number below comes from an output of data_workflow.ipynb. Render with:
    python report/apa_report.py .
"""


def c(name: str) -> str:
    """Format a column or file name in monospace."""
    return f"<font face='Courier'>{name}</font>"


# ---------- Overview ----------
P("Overview", "h1")
P("This project builds a complete, reproducible data workflow (ingestion, cleaning, exploratory analysis and "
  "visualization) in one Jupyter notebook, " + c("data_workflow.ipynb") + ". It uses the <i>Personalize Expedia "
  "Hotel Searches</i> dataset from the ICDM 2013 Kaggle competition (Expedia, 2013): "
  "https://www.kaggle.com/c/expedia-personalized-sort. The dataset records real Expedia hotel search results and "
  "whether each listing shown was clicked or booked. Beyond the required workflow, a Further Investigation section asks why "
  "clicks fall with search position, and separates position bias from the quality of Expedia's ranking.")

# ---------- Dataset Description ----------
P("Dataset Description", "h1")
P("The full training file contains 9,917,530 rows and 54 columns. Each row is one hotel listing shown to one user "
  "in one search. Rows that share a " + c("srch_id") + " were shown together as one result list, and the same hotel "
  "(" + c("prop_id") + ") can appear in many searches, each time with a different price and position. This project "
  "works on a seeded random sample of 200,000 rows, which keeps 197,874 rows and 26 columns after cleaning. The "
  "key variables are " + c("price_usd") + " (nightly price), " + c("prop_starrating") + " and " +
  c("prop_review_score") + " (quality signals), " + c("position") + " (the rank at which the listing was shown) and "
  + c("click_bool") + " and " + c("booking_bool") + " (the outcomes). The column " + c("random_bool") + " flags the "
  "searches in which Expedia showed results in random order instead of its own ranking, and it turned out to be "
  "central to the analysis.")

# ---------- Workflow Description ----------
P("Workflow Description", "h1")
P("The workflow has five steps. First, the notebook loads a seeded random sample of the full search log, saved as "
  + c("expedia_sample.csv") + ". Cleaning then uses three documented functions to fix the date type, drop mostly "
  "empty columns and remove implausible prices. The exploratory analysis uses a reusable grouped-summary function "
  "and a correlation matrix to show how price, quality signals and position relate to clicks and bookings. Three "
  "required figures show the price distribution, price by star rating and click rate by position (Figures 1 to 3), "
  "and two more, in the Further Investigation section, look at position bias (Figures 4 and 5). Finally, the "
  "notebook ends with a written summary of insights, patterns, assumptions and limitations.")

# ---------- Key Decisions and Assumptions ----------
P("Key Decisions and Assumptions", "h1")
P("<b>Sampling.</b> The original file is 2.3 GB, far more than an exploratory analysis needs. The workflow "
  "therefore draws a simple random sample of 200,000 rows with a fixed seed (" + c("SEED = 42") + "). The sample is "
  "random so that it represents the whole file. It is seeded so that the same rows are drawn on every run. The "
  "notebook records this reasoning next to the code. Danchev (2022) describes this as a main benefit of "
  "computational notebooks: they let an analyst record the process and the choice of parameters, and not only the "
  "final results.")
P("<b>Date conversion.</b> " + c("df.info()") + " showed " + c("date_time") + " stored as text (" + c("object") +
  "), although it holds timestamps. As text it cannot be sorted chronologically or split into months or weekdays, so "
  "the first cleaning function converts it to a datetime type. The function returns a copy instead of changing the "
  "DataFrame in place, so that no other cell is changed by accident.")
P("<b>Sparse columns.</b> Columns missing more than half their values were dropped rather than imputed. This "
  "removed the visitor-history columns, " + c("srch_query_affinity_score") + ", all 24 competitor columns "
  "(three for each of the eight competitors), and " + c("gross_bookings_usd") + ", which were missing 52% to 98% of their values. These columns are "
  "empty by design, not by error: most searchers have no booking history, and most competitors had no comparable "
  "offer. Imputing values that were never measured would add false precision. The rule uses a threshold rather than "
  "a list of names, so it can be re-run on a different sample.")
P("<b>Price outliers.</b> Rows above the 99th percentile of " + c("price_usd") + " (599 USD per night) were removed. "
  "The sample's maximum was 1,294,890 USD for one night, and 196 rows were above 2,000 USD, which points to currency "
  "or entry errors rather than real luxury prices. A quantile rule adapts to the data instead of hard-coding one "
  "sample's numbers. At the low end, the minimum was 0.01 USD for one night, and 141 listings cost less than 10 USD. "
  "No hotel room costs that little, so these rows were removed too. Here a fixed floor of 10 USD is used, because a "
  "quantile would always cut some of the cheapest listings, even genuine ones. Together the two rules remove 2,126 "
  "rows, about 1% of the sample. These rows hold only 61 of the 8,983 clicks and 19 of the 5,597 bookings, so almost "
  "no information about the outcomes is lost.")
P("<b>Focus of the exploratory analysis.</b> The analysis centers on how the quality signals (star rating, review "
  "score) and price relate to the two outcomes, clicks and bookings, because that relationship is what a ranking "
  "model would learn. Each figure was designed to test one claim. Figure 1 checks whether price is skewed enough "
  "to need a transformation before modeling. Figure 2 checks whether the price and star rating correlation holds "
  "across the whole distribution, and whether a rating of 0 (unrated) behaves like a real lowest tier. Figure 3 "
  "shows the relationship between position and clicks that the Further Investigation section then takes apart.")

# ---------- Results and Interpretation ----------
P("Results and Interpretation", "h1")
figure("fig1_price_distribution.png", 1, "Distribution of Hotel Price (USD per Night) After Cleaning", 5.2)
P("Price is right-skewed: the middle half of listings cost between 85 and 182 USD per night, with a long tail up to "
  "the 599 USD cleaning cutoff (Figure 1). This suggests a log transformation of price before modeling. The median "
  "price is 121 USD, but the mean is higher, at 147 USD. A few expensive listings pull the mean up, which is what "
  "happens with a right-skewed variable, so the median is the better summary of a typical price here.")
figure("fig2_price_by_star_rating.png", 2, "Hotel Price by Star Rating", 5.2)
P("Price rises with star rating (Pearson <i>r</i> = 0.46). Average prices climb from 83 USD at one star to 266 USD "
  "at five stars, and the spread of prices widens at higher ratings (Figure 2). Listings rated 0 are the exception: "
  "they average 130 USD, more than one- and two-star hotels, which supports reading 0 as \"unrated\" rather than as "
  "the lowest tier. Each box covers the middle half of prices for one star rating, and the line inside it is the "
  "median. The median rises from 70 USD at one star to 112 USD at three stars and 243 USD at five stars, where "
  "the middle half of prices spans 172 to 344 USD. The many dots above the boxes are individual high-priced "
  "listings, and no group goes above 599 USD because of the cleaning cutoff.")
figure("fig3_click_rate_by_position.png", 3, "Click-Through Rate by Search Result Position", 5.4)
P("The next question is how users respond to the listings they are shown. Click-through rate is the share of "
  "listings at a given position that were clicked. It falls sharply over the first four positions, from 19.4% at "
  "position 1 to 8.4% at position 4, "
  "and then more slowly, to under 5% by position 9 (Figure 3). Positions 5, 11, 17 and 23 do not fit this "
  "pattern. These slots, every sixth position, hold only about 380 to 460 listings each, against roughly 5,000 to "
  "8,000 at the positions around them, and almost none were clicked (0% to 1.1%). The data does not explain why "
  "these slots are so rarely filled, so their short bars are treated as a data quirk rather than part of the "
  "decline. After position 12 the "
  "bars level off: up to position 30, the click rate stays between 1.3% and 3.6%, apart from the rarely filled "
  "slots.")
figure("fig4_click_rate_random_vs_ranked.png", 4, "Click-Through Rate by Position, Random Versus Ranked Order", 5.4)
P("The Further Investigation section separates two causes of that decline. In searches with random order (" +
  c("random_bool") + " = 1), click rate still falls with position, so people click higher listings regardless of "
  "quality. In searches ranked by Expedia, the click rate is higher at the top: 21.2% against 15.2% at position 1, "
  "and the gap narrows to under one point by position 4 (Figure 4). That extra gap is the share of the decline that "
  "comes from the ranking algorithm placing better listings first.")
figure("fig5_permutation_importance.png", 5, "Permutation Importance of Each Feature for Predicting a Click", 5.2)
P("A logistic regression with permutation importance shows how dominant position is once the other features are "
  "held constant: its importance (0.229) is more than 100 times that of any other feature (0.0007 to 0.0016), as "
  "Figure 5 shows. An engineered feature, each listing's price rank within its own search, did not beat raw price "
  "in a simple correlation with clicks (−0.001 against −0.022). This was the opposite of what was expected, and it "
  "is reported as found; a model that can use non-linear comparisons within a search may still find the feature "
  "useful. Both outcomes are rare: 4.51% of listings were clicked and 2.82% were booked, although 62.52% of clicks "
  "led to a booking.")

# ---------- Responsible Practice ----------
P("Responsible Practice (Bias and Data Quality)", "h1")
P("The largest bias risk in this dataset is structural, not a cleaning artifact. " + c("click_bool") + " is not a "
  "neutral signal of hotel quality, because Expedia's own ranking chose the position at which each hotel was shown. "
  "Joachims et al. (2005) showed with eye-tracking that users click top-ranked results more often partly because "
  "they trust the ranking, so clicks are biased and cannot be read as absolute judgments of relevance. Treating "
  "clicks as ground truth for user preference would therefore partly re-learn Expedia's existing ranking.")
P("To reduce this risk, the analysis used the randomly ordered searches as a comparison group, which separates the "
  "effect of position from the effect of the ranking (Figure 4). For model training, the next step would be to "
  "estimate click propensity by position from that subset and use it to re-weight the full data, instead of "
  "ignoring the bias or discarding the roughly 70% of searches that were ranked.")
P("The cleaning choices carry smaller risks. The 50% missing-value cutoff, the 99th-percentile price cutoff and the 10 USD price floor are "
  "reasonable but somewhat arbitrary, and the price cutoff makes extreme prices look rarer than they are. Dropping "
  "the sparse competitor and visitor-history columns may also remove a weak signal for returning visitors. A "
  "sensitivity check with other cutoffs would show whether the main findings depend on these choices. Finally, the "
  "rarely filled positions (5, 11, 17 and 23) are a data-quality issue that was flagged rather than explained away.")

# ---------- Reproducibility ----------
P("Reproducibility", "h1")
P("Another person can re-run the whole workflow from the GitHub repository. " + c("requirements.txt") + " was "
  "created with " + c("pip freeze") + " in a clean virtual environment, so it lists every package the notebook "
  "needs at its exact version, and " + c("pip install -r requirements.txt") + " rebuilds that environment. Danchev "
  "(2022) recommends the same practice: a requirements file that pins package versions lets a fresh environment "
  "match the original and avoids errors caused by later package updates. The 200,000-row sample is committed, so the "
  "notebook runs from top to bottom without the 2.3 GB original, and anyone who downloads " + c("train.csv") +
  " can rebuild the identical sample with the fixed seed.")
P("The project was tracked in Git, with commits made as each part of the workflow was completed. Development happened on a separate "
  + c("dev") + " branch, which was merged into " + c("main") + " for submission, so the repository's history shows "
  "how the work progressed.")

# ---------- Future Integration Reflections ----------
P("Future Integration Reflections", "h1")
P("For a machine learning model, I would compute the cleaning thresholds on the training data only and split by " +
  c("srch_id") + " and by date, so that no search or later period leaks into training. " + c("gross_bookings_usd") +
  " would stay excluded because it only exists after a booking, and " + c("position") + " would be dropped or "
  "corrected with propensity weights from the random-order searches. Before training a neural network, I would "
  "log-transform price (Figure 1) and scale the numeric inputs. Because clicks are rare (4.51%), I would use a "
  "ranking loss and a metric such as NDCG instead of accuracy. Agentic automation could re-run the documented "
  "cleaning and analysis functions on new data and flag when a result, such as the gap in Figure 4, drifts. Changes "
  "to the cleaning thresholds or the dropped columns should still need human review, because those choices shape "
  "every result.")

# ---------- Summary ----------
P("Summary", "h1")
P("This workflow turned a 2.3 GB search log into a clean, reproducible 200,000-row sample and explored what drives "
  "clicks and bookings. The clearest pattern is that price rises with star rating (r = 0.46, Figure 2). The most "
  "important finding is about position: clicks fall sharply over the first positions (Figure 3), and the "
  "random-order searches show that part of this drop is position bias, not better hotels at the top (Figure 4). "
  "The main assumptions are the seeded random sample, the 50% missing-value cutoff and the two price cutoffs "
  "(above the 99th percentile and below 10 USD). The main limitation is that clicks reflect Expedia's own ranking, so they are a biased signal of what "
  "users prefer, and a ranking model built on them would need to correct for that.")

# ---------- Sources and Citations ----------
page_break()
P("Sources and Citations", "h1")
for r in [
    "Danchev, V. (2022). Reproducible data science with Python: An open learning resource. <i>Journal of Open Source "
    "Education, 5</i>(56), 156. https://doi.org/10.21105/jose.00156",
    "Expedia. (2013). <i>Personalize Expedia hotel searches – ICDM 2013</i> [Data set]. Kaggle. "
    "https://www.kaggle.com/c/expedia-personalized-sort",
    "Joachims, T., Granka, L., Pan, B., Hembrooke, H., &amp; Gay, G. (2005). Accurately interpreting clickthrough data "
    "as implicit feedback. In <i>Proceedings of the 28th Annual International ACM SIGIR Conference on Research and "
    "Development in Information Retrieval</i> (pp. 154–161). ACM. https://doi.org/10.1145/1076034.1076063",
]:
    P(r, "ref")
