import { test, expect } from "@playwright/test";
test("Demo to JD to board to follow-up", async ({ page }) => {
  await page.goto("/");
  const click = (name) =>
    page.getByRole("button", { name, exact: true }).click();
  await click("Explore Demo →");
  await expect(page.getByText("Kite & Fern").first()).toBeVisible();
  if (process.env.CAPTURE)
    await page.screenshot({
      path: "../evidence/screenshots/today.png",
      fullPage: true,
    });
  await page.getByText("+ Add application").click();
  await page
    .getByLabel("Paste a job description")
    .fill(
      "Company: Orchid Example\nRole: Java Developer\nLocation: Remote\nJava SQL Docker",
    );
  await click("Analyze JD");
  await expect(page.getByText(/skill overlap/)).toContainText("fallback");
  await page.getByLabel("Status").selectOption("Applied");
  await page.getByLabel("Date applied").fill("2026-01-01");
  await click("Save application");
  await expect(page.getByText("Orchid Example")).toBeVisible();
  await page.setViewportSize({ width: 390, height: 844 });
  await expect(page.getByLabel("Stage for Orchid Example")).toBeVisible();
  expect(
    await page.evaluate(() => document.documentElement.scrollWidth),
  ).toBeLessThanOrEqual(390);
  await page.getByRole("link", { name: "Today" }).click();
  const task = page
    .locator("article")
    .filter({ hasText: "Orchid Example" })
    .first();
  await task.getByText("View draft or reminder").click();
  await task.getByRole("button", { name: "✓ Done" }).click();
  await expect(
    page.locator("article").filter({ hasText: "Orchid Example" }),
  ).toHaveCount(2);
  await page.getByRole("link", { name: "Settings" }).click();
  await click("Save settings");
  await expect(page.getByText("Settings saved")).toBeVisible();
  await page.getByRole("link", { name: "Stats" }).click();
  await expect(page.getByText("Response rate by source")).toBeVisible();
});
