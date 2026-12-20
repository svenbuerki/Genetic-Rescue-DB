# Inflorescence-architecture pilot, step 2: scorability, repeatability and added value.
# Inputs: sample.csv (from 01_select_sample.py) and scores/score_A*.csv, score_B*.csv
#         (two independent blind reads, SCORING_PROTOCOL.md).
# Moved 2026-12-20 from LEPA_bet-hedging/Inflorescence_pilot/02_analyse_pilot.R so that all phenotyping
# scripts live in SQL_DB/Multimedia_pipeline/. Reads and writes the pilot folder given as the argument.
# Usage:  Rscript SQL_DB/Multimedia_pipeline/phenotype_raceme_02_analyse.R PILOT_DIR
#         PILOT_DIR (required) holds sample.csv and scores/; results/ is written there.
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 1) stop("usage: Rscript phenotype_raceme_02_analyse.R PILOT_DIR")
setwd(args[1])
suppressPackageStartupMessages({library(dplyr); library(tidyr); library(readr); library(ggplot2); library(patchwork)})
dir.create("results", showWarnings = FALSE)

smp <- read_csv("sample.csv", show_col_types = FALSE) |>
  mutate(year = factor(year), sizeClass = factor(sizeClass, c("small", "medium", "large")))
rd <- function(r) bind_rows(lapply(sort(Sys.glob(sprintf("scores/score_%s*.csv", r))), function(f)
  read_csv(f, col_types = cols(.default = "c")))) |> mutate(read = r)
sc <- bind_rows(rd("A"), rd("B")) |>
  mutate(across(c(n_basal_stems, n_raceme_tips, max_branch_order, branching_class),
                ~ suppressWarnings(as.numeric(.x))),
         tips_capped = tolower(tips_capped) == "yes")
stopifnot(all(table(sc$read) == 90))

# ---- 1. alignment check: board number read by the scorer vs the occurrenceID -------------
al <- sc |> left_join(smp |> select(pilotID, occurrenceID), by = "pilotID") |>
  mutate(board = suppressWarnings(as.numeric(board_number)), match = board == occurrenceID)
cat("Board number = occurrenceID:", sum(al$match, na.rm = TRUE), "of", nrow(al),
    "reads (NA:", sum(is.na(al$board)), ")\n")
print(al |> filter(!match | is.na(match)) |> select(read, pilotID, board_number, occurrenceID))

d <- sc |> left_join(smp, by = "pilotID")

# ---- 2. scorability by size class and year --------------------------------------------------
scor <- d |> group_by(year, sizeClass) |>
  summarise(n_reads = n(),
            countable = mean(!is.na(n_raceme_tips) & !tips_capped & branching_class < 3),
            class3 = mean(branching_class == 3, na.rm = TRUE),
            capped = mean(tips_capped),
            basal_NA = mean(is.na(n_basal_stems)),
            conf_high = mean(confidence == "high"), .groups = "drop")
print(scor, width = 200)
write_csv(scor, "results/scorability.csv")

# ---- 3. repeatability between the two reads -------------------------------------------------
w <- d |> select(pilotID, year, sizeClass, crown_cm, height_cm, seed_yield, read, n_basal_stems,
                 n_raceme_tips, tips_capped, max_branch_order, branching_class) |>
  pivot_wider(names_from = read, values_from = c(n_basal_stems, n_raceme_tips, tips_capped,
                                                 max_branch_order, branching_class))
icc_a1 <- function(x, y) {                     # ICC(2,1), absolute agreement (Shrout & Fleiss 1979)
  ok <- is.finite(x) & is.finite(y); m <- cbind(x[ok], y[ok]); n <- nrow(m); k <- 2
  gm <- mean(m); msr <- k * sum((rowMeans(m) - gm)^2) / (n - 1)
  msc <- n * sum((colMeans(m) - gm)^2) / (k - 1)
  mse <- sum((m - outer(rowMeans(m), colMeans(m), "+") + gm)^2) / ((n - 1) * (k - 1))
  c(n = n, ICC = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n))
}
kappa_w <- function(x, y, lev) {               # quadratic-weighted Cohen's kappa
  ok <- !is.na(x) & !is.na(y); x <- factor(x[ok], lev); y <- factor(y[ok], lev)
  o <- table(x, y) / sum(ok); e <- outer(rowSums(o), colSums(o)); K <- length(lev)
  W <- 1 - outer(1:K, 1:K, function(i, j) (i - j)^2) / (K - 1)^2
  c(n = sum(ok), agree = sum(diag(o)), kappa_w = (sum(W * o) - sum(W * e)) / (1 - sum(W * e)))
}
both_tips <- with(w, !tips_capped_A & !tips_capped_B)
rep <- bind_rows(
  lapply(c("all", "2025", "2026"), function(yr) {
    s <- if (yr == "all") rep(TRUE, nrow(w)) else w$year == yr
    tibble(trait = c("log(raceme tips + 1)", "basal stems"), year = yr,
           n = c(icc_a1(log1p(w$n_raceme_tips_A[s & both_tips]), log1p(w$n_raceme_tips_B[s & both_tips]))["n"],
                 icc_a1(w$n_basal_stems_A[s], w$n_basal_stems_B[s])["n"]),
           ICC = c(icc_a1(log1p(w$n_raceme_tips_A[s & both_tips]), log1p(w$n_raceme_tips_B[s & both_tips]))["ICC"],
                   icc_a1(w$n_basal_stems_A[s], w$n_basal_stems_B[s])["ICC"]))
  }))
kb <- kappa_w(w$branching_class_A, w$branching_class_B, 1:3)
ko <- kappa_w(w$max_branch_order_A, w$max_branch_order_B, 0:2)
rep <- bind_rows(rep, tibble(trait = c("branching class (weighted kappa)", "max branch order (weighted kappa)"),
                             year = "all", n = c(kb["n"], ko["n"]), ICC = c(kb["kappa_w"], ko["kappa_w"]),
                             exact_agreement = c(kb["agree"], ko["agree"])))
print(rep)
write_csv(rep, "results/repeatability.csv")
w <- w |> mutate(tips_diff_pct = 100 * (n_raceme_tips_A - n_raceme_tips_B) /
                   ((n_raceme_tips_A + n_raceme_tips_B) / 2))
cat("Median |A-B| difference in raceme tips (% of mean), uncapped:",
    round(median(abs(w$tips_diff_pct[both_tips]), na.rm = TRUE), 1), "\n")

# ---- 4. consensus trait, relation to size and added value for seed yield -------------------
w <- w |> mutate(
  tips = ifelse(both_tips, (n_raceme_tips_A + n_raceme_tips_B) / 2, NA),
  countable = !is.na(tips) & branching_class_A < 3 & branching_class_B < 3,
  stems = (n_basal_stems_A + n_basal_stems_B) / 2)
write_csv(w, "results/pilot_scores_wide.csv")
cw <- w |> filter(countable, seed_yield > 0, tips > 0)
cat("\nCountable plants used for the yield test:", nrow(cw), "\n")
print(cor.test(log(cw$crown_cm), log(cw$tips), method = "spearman", exact = FALSE))
m0 <- lm(log10(seed_yield) ~ log10(crown_cm) + year, cw)
m1 <- update(m0, . ~ . + log10(tips))
print(summary(m1)$coefficients)
print(anova(m0, m1))
loo <- function(m) sqrt(mean((residuals(m) / (1 - hatvalues(m)))^2))
yield_test <- tibble(n = nrow(cw), R2_crown = summary(m0)$r.squared, R2_crown_tips = summary(m1)$r.squared,
                     LOO_RMSE_crown = loo(m0), LOO_RMSE_crown_tips = loo(m1),
                     tips_slope = coef(m1)["log10(tips)"], p_tips = anova(m0, m1)$`Pr(>F)`[2])
print(yield_test)
write_csv(yield_test, "results/yield_test.csv")

# ---- 5. figure ---------------------------------------------------------------------------------
yc <- c("2025" = "#0072B2", "2026" = "#E69F00")
pA <- ggplot(w |> filter(both_tips), aes(n_raceme_tips_A, n_raceme_tips_B, colour = year)) +
  geom_abline(linetype = 2, colour = "grey60") + geom_jitter(width = .15, height = .15, size = 2, alpha = .8) +
  scale_x_log10() + scale_y_log10() + scale_colour_manual(values = yc) +
  labs(x = "Raceme tips, read A", y = "Raceme tips, read B", title = "A  Repeatability") + theme_bw()
pB <- scor |> mutate(not_countable = 1 - countable) |>
  ggplot(aes(sizeClass, not_countable, fill = year)) + geom_col(position = position_dodge(.8), width = .7) +
  scale_fill_manual(values = yc) + scale_y_continuous(labels = scales::percent, limits = c(0, 1)) +
  labs(x = "Size class", y = "Reads not countable (mound or capped)", title = "B  Scorability") + theme_bw() + guides(fill = "none")
pC <- ggplot(w |> filter(countable), aes(crown_cm, tips, colour = year)) + geom_point(size = 2) +
  scale_x_log10() + scale_y_log10() + scale_colour_manual(values = yc) +
  labs(x = "Crown width (cm)", y = "Raceme tips (mean of reads)", title = "C  Racemes vs. plant size") + theme_bw() + guides(colour = "none")
cw$res_y <- residuals(lm(log10(seed_yield) ~ log10(crown_cm) + year, cw))
cw$res_t <- residuals(lm(log10(tips) ~ log10(crown_cm) + year, cw))
pD <- ggplot(cw, aes(res_t, res_y, colour = year)) + geom_point(size = 2) +
  geom_smooth(aes(group = 1), method = "lm", se = TRUE, colour = "black", formula = y ~ x) +
  scale_colour_manual(values = yc) +
  labs(x = "Raceme tips | crown (residual, log10)", y = "Seed yield | crown (residual, log10)",
       title = "D  Racemes beyond size") + theme_bw() + guides(colour = "none")
ggsave("results/Inflorescence_pilot.png", (pA + pB) / (pC + pD) + plot_layout(guides = "collect"),
       width = 10, height = 8.5, dpi = 200)
cat("wrote results/Inflorescence_pilot.png\n")
