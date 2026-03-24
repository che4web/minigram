import axios from "axios";

export default function toURLParams(filters: any) {
  const params = new URLSearchParams();
  for (const f in filters) {
    if (Array.isArray(filters[f])) {
      for (const p of filters[f]) {
        if (p) {
          params.append(f, p);
        }
      }
    } else if (filters[f] && filters[f].id) {
      params.append(f, filters[f]["id"]);
    } else {
      if (filters[f] != undefined) {
        params.append(f, filters[f]);
      }
    }
  }
  return params;
}

export interface BaseModel {
  id?: number;
}

export async function filter<T>(params: object, url: String): Promise<T[]> {
  return (await axios.get<T[]>("/api/" + url + "/?" + toURLParams(params)))
    .data;
}

export async function get<T>(params: String, url: String): Promise<T> {
  return (await axios.get<T>("/api/" + url + "/" + params + "/")).data;
}
export async function post_url<T>(
  url: String,
  url2: String,
  obj: Object,
  id?: Number,
): Promise<T> {
  if (id) {
    return (
      await axios.post<T>("/api/" + url + "/" + id + "/" + url2 + "/", obj)
    ).data;
  } else {
    return (await axios.post<T>("/api/" + url + "/" + url2 + "/", obj)).data;
  }
}

export async function save<T extends BaseModel>(
  obj: T,
  url: String,
): Promise<T> {
  if (obj.id) {
    return (await axios.patch<T>("/api/" + url + "/" + obj.id + "/", obj)).data;
  } else {
    return (await axios.post<T>("/api/" + url + "/", obj)).data;
  }
}
export async function update<T extends BaseModel>(
  obj: T,
  url: String,
): Promise<T> {
  return (await axios.put<T>("/api/" + url + "/" + obj.id + "/", obj)).data;
}
export async function _delete<T>(id: string, url: String): Promise<T> {
  return (await axios.delete<T>("/api/" + url + "/" + id + "/")).data;
}
export interface Reposigory<T> {
  get(id: String): Promise<T>;
  filter(params: Object): Promise<T[]>;
  save(obj: T): Promise<T>;
  post(url: String, obj: Object): Promise<Object>;
}

export function apiConstructor<T extends BaseModel>(
  url: String,
): Reposigory<T> {
  return {
    async get(id: String): Promise<T> {
      return await get<T>(id, url);
    },

    async filter(params: Object): Promise<T[]> {
      return await filter<T>(params, url);
    },
    async save(obj: T): Promise<T> {
      return await save(obj, url);
    },
    async delete(id: String): Promise<T> {
      return await _delete<T>(id, url);
    },
    async post(url2: String, obj: Object, id?: Number): Promise<Object> {
      return await post_url(url, url2, obj, id);
    },
  };
}
