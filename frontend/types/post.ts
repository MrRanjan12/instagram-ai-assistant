export type PostStatus = "pending" | "posted" | "failed";

export interface Post {
    id: number;
    image_url: string;
    caption: string;
    scheduled_time: string;
    status: PostStatus;

}
