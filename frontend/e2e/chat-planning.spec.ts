import { expect, test } from "@playwright/test";

test("用户发出模糊请求后，界面显示追问", async ({ page }) => {
  await page.goto("/");
  await page.getByPlaceholder("说一句你想去做什么").fill("周末想出去逛逛");
  await page.getByRole("button", { name: "发送" }).click();

  await expect(page.getByText("这次更希望怎么出行")).toBeVisible();
});
