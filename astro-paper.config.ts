import { defineAstroPaperConfig } from "./src/types/config";

export default defineAstroPaperConfig({
  site: {
    url: "https://akeaswaran.me",
    title: "Akshay Easwaran",
    description: "A software engineer with a mild sports addiction.",
    author: "Akshay Easwaran",
    profile: "https://akeaswaran.me/about",
    ogImage: "default-og.jpeg",
    lang: "en",
    timezone: "America/New_York",
    dir: "ltr",
  },
  posts: {
    perPage: 10,
    perIndex: 5,
  },
  features: {
    lightAndDarkMode: false,
    dynamicOgImage: false,
    showArchives: true,
    showBackButton: true,
    editPost: {
      enabled: false,
    },
    search: "pagefind",
    toc: true,
  },
  socials: [
    { name: "github",   url: "https://github.com/akeaswaran" },
    { name: "mail",     url: "mailto:akeaswaran@me.com" },
    { name: "linkedin", url: "https://www.linkedin.com/in/akeaswaran/" },
  ],
  shareLinks: [
  ],
});